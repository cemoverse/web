#!/usr/bin/python3
"""Build the site's pages from the weekly export. Standard library only; runs on the stock macOS Python 3.9.

usage: /usr/bin/python3 tools/build.py [--root DIR] [--check]
  reads   <root>/data/weeks/<week>.json (schema cemoverse-public/1) and site/*.tpl.html next to this script
  writes  <root>/w/<week>/index.html   one page per week
          <root>/index.html            the newest week
          <root>/archive/index.html    every week, newest first
          <root>/cards/<week>/index.html   the issue as 1080x1350 cards for Instagram: ?card=N shows one, ?card=week the whole week on one picture, no
                                       parameter shows them all in a row; always noindex (cards_data() below)
  --check writes nothing and exits 1 if a build would change a file.
Deterministic: no clock, sorted keys, and a file is written only when its bytes change.
exit: 0 ok · 1 --check found changes · 2 bad input, a template that breaks a rule in lint(), or a price/age field in the data (nothing is written)

The page script reads window.CMV_DATA. page_data() builds it from the export field by field, so nothing else in the
export reaches a page:
  week      id, starts, ends, label, lede, days{date: {text}}, inks{combo}         (order, owner_picks, "by" dropped)
  events    id, title, date, time, doors, time_tbd, series, venue{name, neighborhood}, artists[{name, slug, role}],
            genres, note, owner_pick, ticket_url, info_url, listen_url; ics becomes a path relative to the page;
            absent artists/genres become []; events with status "cancelled" are left out
            (slug, week_id, status, end, free, order, badge, venue.slug/address/borough, artists[].link dropped)
  artists   {slug: {name, appearances[{date, venue, title}], moved_up{venue, year}}}  (schema, slug, related dropped)
  albums, meetup, guides   passed through key by key when the export has them; guides[].href made relative
  archive   not from the export's "previous": built here from the earlier weeks that have a data file (so every link
            has a page), oldest first: {id, starts, ends, label, inks, href, shows[{date, time, doors, genres,
            owner_pick}]}; shows only feed the small cover drawing
  published true (as_of, schema dropped)
"""
import argparse
import datetime
import html
import json
import os
import re
import sys

NOINDEX = True          # one switch: every built page carries <meta name="robots" content="noindex"> while this is True
ARCHIVE_TILES = 8       # earlier weeks shown under an issue; archive/ lists them all
ONE_ROWS = 18           # shows on the single picture of the week
CARDS_MAX = 8           # Instagram cards per issue: cover + days + closing
CARD_ROWS = 5           # show lines on one day card
HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(os.path.dirname(HERE), "site")
ROBOTS = '<meta name="robots" content="noindex">'

# Rules for the templates' own source (markup, script, comments): what we write must never say these. The show data
# is not word-checked here: an act can be called "Spider" or "Model", and the copy was approved upstream.
RULES = [
    ("word list", re.compile(r"\b(spiders?|agents?|bots?|models?|personas?|boards?|shortlists?|registr(?:y|ies)|curation)\b", re.I)),
    ("word list", re.compile(r"\bA\.?I\b\.?")),
    ("price", re.compile(r"[$€£]\s?\d|\b\d+\s?(?:usd|dollars|bucks)\b|\"(?:price|free|cost)\w*\"\s*:", re.I)),
    ("age limit", re.compile(r"(?<![\w.])(?:16|18|19|21)\+(?![\w(.])|\ball[- ]ages\b|\b(?:16|18|19|21)\s?(?:and|&)\s?(?:over|up|older)\b|\"age\w*\"\s*:", re.I)),
]


# The one check on a built page's data: the export never carries price or age fields.
DATA_KEYS = re.compile(r"\"(?:price|cost|age)\w*\"\s*:", re.I)


class Stop(Exception):
    """Bad input or a broken rule: main() prints it and exits 2."""


def lint(text):
    """-> ['price: …context…', ...] for every rule the page source breaks."""
    out = []
    for name, rx in RULES:
        for m in rx.finditer(text):
            out.append("%s: %r in %r" % (name, m.group(0), text[max(0, m.start() - 40):m.end() + 40]))
    return out


def take(src, keys):
    return {k: src[k] for k in keys if src.get(k) is not None}


def rel(prefix, path):
    return path if re.match(r"[a-z][a-z0-9+.-]*:|//|#", path) else prefix + path.lstrip("/")


def week_no(doc):
    return int(doc["week"]["id"].split("-w")[1])


def live(doc):
    return [e for e in doc.get("events") or [] if e.get("status") != "cancelled"]


def page_data(doc, older, root, issues):
    """The export's week file -> window.CMV_DATA (the mapping in the module docstring). `root` and `issues` are the
    relative paths from the page to the site root and to w/."""
    w = doc["week"]
    week = take(w, ("id", "starts", "ends", "label", "lede"))
    week["days"] = {d: {"text": n["text"]} for d, n in (w.get("days") or {}).items() if n.get("text")}
    if isinstance((w.get("inks") or {}).get("combo"), int):
        week["inks"] = {"combo": w["inks"]["combo"]}
    events = []
    for e in live(doc):
        x = take(e, ("id", "title", "date", "time", "doors", "series", "note", "ticket_url", "info_url", "listen_url"))
        x["time_tbd"] = bool(e.get("time_tbd"))
        x["owner_pick"] = bool(e.get("owner_pick"))
        x["venue"] = take(e.get("venue") or {}, ("name", "neighborhood"))
        x["artists"] = [take(a, ("name", "slug", "role")) for a in e.get("artists") or []]
        x["genres"] = list(e.get("genres") or [])
        if e.get("ics"):
            x["ics"] = rel(root, e["ics"])
        events.append(x)
    artists = {}
    for slug, a in (doc.get("artists") or {}).items():
        artists[slug] = {"name": a["name"],
                         "appearances": [take(p, ("date", "venue", "title")) for p in a.get("appearances") or []]}
        if (a.get("moved_up") or {}).get("venue"):
            artists[slug]["moved_up"] = take(a["moved_up"], ("venue", "year"))
    for e in doc.get("events") or []:  # the export sets moved_up on the show's own artist entry
        for a in e.get("artists") or []:
            if (a.get("moved_up") or {}).get("venue") and a.get("slug") in artists:
                artists[a["slug"]].setdefault("moved_up", take(a["moved_up"], ("venue", "year")))
    data = {"published": True, "week": week, "events": events, "artists": artists, "archive": [], "albums": []}
    for al in doc.get("albums") or []:
        data["albums"].append(take(al, ("id", "artist", "title", "label", "year_original", "reissue", "blurb", "artwork",
                                        "links", "via", "related_artist_slugs", "related_event_ids")))
    ids = {e["id"] for e in events}
    if (doc.get("meetup") or {}).get("event_id") in ids:
        data["meetup"] = take(doc["meetup"], ("event_id", "meet_time", "meet_spot", "note", "rsvp_url"))
    guides = [dict(take(g, ("id", "title", "dates")), href=rel(root, g["href"]))
              for g in doc.get("guides") or [] if g.get("title") and g.get("href")]
    if guides:
        data["guides"] = guides
    for o in older[-ARCHIVE_TILES:]:
        a = take(o["week"], ("id", "starts", "ends", "label"))
        if isinstance((o["week"].get("inks") or {}).get("combo"), int):
            a["inks"] = {"combo": o["week"]["inks"]["combo"]}
        a["href"] = "%s%s/" % (issues, a["id"])
        a["shows"] = [dict(take(e, ("date", "time", "doors")), genres=list(e.get("genres") or []),
                           owner_pick=bool(e.get("owner_pick"))) for e in live(o)]
        data["archive"].append(a)
    return data


def clock(t):
    h, m = int(t[:2]), t[3:5]
    return "%d%s %s" % (h % 12 or 12, "" if m == "00" else ":" + m, "pm" if h >= 12 else "am")


def hour(e):
    """Where a show sits in the night, 0 (noon) to 1 (4 am), as the issue page's cover drawing places it."""
    t = e.get("time") or e.get("doors")
    if not t:
        return 0.55
    h = int(t[:2]) + int(t[3:5]) / 60.0
    return round(min(1.0, max(0.0, ((h + 24 if h < 12 else h) - 12) / 16)), 3)


def card_show(e):
    heads = [a["name"] for a in e.get("artists") or [] if a.get("role") == "headliner"]
    when = clock(e["time"]) if e.get("time") and not e.get("time_tbd") else "doors " + clock(e["doors"]) if e.get("doors") else "TBA"
    x = {"time": when, "lead": ", ".join(heads[:2]) or e["title"], "venue": (e.get("venue") or {}).get("name") or "",
         "at": hour(e), "pick": bool(e.get("owner_pick"))}
    if len(heads) > 2:
        x["extra"] = len(heads) - 2
    return x


def cards_data(doc, inks):
    """The export's week file -> window.CMV_CARDS: at most CARDS_MAX cards. A cover (label, lede), one card per day
    that has shows (day note, up to CARD_ROWS show lines: time, headliners, venue, the pick mark) and a closing card
    when there is room for it. A day with more shows than fit keeps the first ones in the issue's own order and says
    how many more are on the site ("more"); while cards are to spare, the busiest such day is split over two instead.
    Only these fields reach the cards; no notes on shows, no links."""
    w, by = doc["week"], {}
    for rank, e in enumerate(live(doc)):
        by.setdefault(e["date"], []).append((rank, e))
    days = sorted(by)[:CARDS_MAX - 1]
    close = len(days) + 2 <= CARDS_MAX
    spare, split = CARDS_MAX - 1 - close - len(days), set()
    for d in sorted(days, key=lambda d: (-len(by[d]), d)):
        if spare > 0 and len(by[d]) > CARD_ROWS:
            split.add(d)
            spare -= 1
    cards = [{"kind": "cover"}]
    for d in days:
        keep = sorted(by[d][:CARD_ROWS * (2 if d in split else 1)], key=lambda x: (x[1].get("time") or x[1].get("doors") or "99", x[0]))
        shows, cut = [card_show(e) for _, e in keep], (len(keep) + 1) // 2 if d in split else len(keep)
        parts = [p for p in (shows[:cut], shows[cut:]) if p]
        for i, part in enumerate(parts):
            card = {"kind": "day", "date": d, "shows": part}
            note = ((w.get("days") or {}).get(d) or {}).get("text")
            if note and i == 0:
                card["note"] = note
            if len(parts) > 1:
                card["part"] = [i + 1, len(parts)]
            if i == len(parts) - 1 and len(by[d]) > len(keep):
                card["more"] = len(by[d]) - len(keep)
            cards.append(card)
    if close:
        cards.append({"kind": "close"})
    # the whole week on one picture (?card=week): the owner's picks when the week has any, else every show
    picks = [e for e in live(doc) if e.get("owner_pick")]
    chosen = sorted(picks or live(doc), key=lambda e: (e["date"], e.get("time") or e.get("doors") or "99"))[:ONE_ROWS]
    one = {"picks": bool(picks), "more": len(live(doc)) - len(chosen), "days": []}
    for e in chosen:
        if not one["days"] or one["days"][-1]["date"] != e["date"]:
            one["days"].append({"date": e["date"], "shows": []})
        one["days"][-1]["shows"].append(take(card_show(e), ("lead", "extra", "venue", "pick")))
    day0 = datetime.date.fromisoformat(w["starts"])
    field = [[round((datetime.date.fromisoformat(e["date"]) - day0).days / 6.0, 3), hour(e), 1 if e.get("owner_pick") else 0]
             for e in live(doc)[:16]]
    combo = (w.get("inks") or {}).get("combo")
    pair = inks["combos"][combo if isinstance(combo, int) and 0 <= combo < len(inks["combos"]) else (week_no(doc) + 8) % 20]
    return {"week": dict(take(w, ("id", "label", "lede")), no=week_no(doc)), "cards": cards, "one": one, "field": field,
            "inks": [take(inks["inks"][n], ("name", "hex", "tl")) for n in pair]}


def ink_table(issue_tpl):
    """The issue page's ink table and its 20 pairs, read from the template so the cards can never print other inks."""
    got = {k: re.search(r"^  var %s = (.+);$" % k, issue_tpl, re.M) for k in ("INKS", "COMBOS")}
    if not all(got.values()):
        raise Stop("site/issue.tpl.html: the INKS and COMBOS lines were not found")
    return {"inks": json.loads(got["INKS"].group(1)), "combos": json.loads(got["COMBOS"].group(1))}


def cards_page(tpl, issue_tpl, doc):
    data = cards_data(doc, ink_table(issue_tpl))
    blob = json.dumps(data, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    blob = blob.replace("<", "\\u003c").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")
    css = issue_tpl[issue_tpl.index("/* ===== tokens"):issue_tpl.index("/* ===== base")]
    return fill(tpl, {"@@TITLE@@": html.escape("Cemoverse · Week %d · cards" % week_no(doc)), "/*@@CSS@@*/": css.rstrip(),
                      "@@ROBOTS@@": ROBOTS, "@@ROOT@@": "../../", "/*@@DATA@@*/": blob})


def fill(tpl, values):
    for key, val in values.items():
        tpl = tpl.replace(key, val)
    left = re.search(r"@@[\w{}]*@@", tpl)
    if left:
        raise Stop("unfilled template marker %s" % left.group(0))
    return tpl


def modules(tpl, on):
    """Keep or drop each <!--@@name{@@--> … <!--@@}name@@--> block: a module with no data leaves no markup behind."""
    def sub(m):
        return m.group(2) if on[m.group(1)] else ""
    return re.sub(r"<!--@@(\w+)\{@@-->\n?(.*?)<!--@@\}\1@@-->\n?", sub, tpl, flags=re.S)


def issue_page(tpl, doc, older, root, issues):
    data = page_data(doc, older, root, issues)
    w = data["week"]
    title = "Cemoverse · Week %d · %s" % (week_no(doc), w["label"])
    blob = json.dumps(data, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    blob = blob.replace("<", "\\u003c").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")
    page = modules(tpl, {
        "picks": any(e["owner_pick"] for e in data["events"]),
        "meetup": "meetup" in data,
        "albums": bool(data["albums"]),
        "guides": "guides" in data,
        "archive": bool(data["archive"]),
    })
    return fill(page, {
        "@@TITLE@@": html.escape(title),
        "@@DESCRIPTION@@": html.escape((w.get("lede") or "NYC live music, one issue a week.").replace("*", "")),
        "@@ROBOTS@@\n": ROBOTS + "\n" if NOINDEX else "",
        "@@WEEK_NO@@": str(week_no(doc)),
        "@@WEEK_LABEL@@": html.escape(w["label"]),
        "@@ROOT@@": root,
        "/*@@DATA@@*/": blob,
    })


def archive_page(tpl, issue_tpl, weeks):
    css = issue_tpl[issue_tpl.index("/* ===== tokens"):issue_tpl.index("/* ===== cover")]
    css += issue_tpl[issue_tpl.index("/* ===== sections"):issue_tpl.index("/* ===== the week")]
    rows = ['      <li><a href="../w/%s/"><span class="g-t">Week %d</span><span class="g-d">%s</span></a></li>'
            % (d["week"]["id"], week_no(d), html.escape(d["week"]["label"])) for d in reversed(weeks)]
    return fill(tpl, {"/*@@CSS@@*/": css.rstrip(), "@@ISSUES@@": "\n".join(rows),
                      "@@ROBOTS@@\n": ROBOTS + "\n" if NOINDEX else ""})


def load_weeks(root):
    """Every data/weeks/<week>.json, oldest first."""
    folder, weeks = os.path.join(root, "data", "weeks"), []
    for name in sorted(os.listdir(folder)) if os.path.isdir(folder) else []:
        if not name.endswith(".json"):
            continue
        with open(os.path.join(folder, name), encoding="utf-8") as f:
            doc = json.load(f)
        if doc.get("week", {}).get("id") != name[:-5] or not re.match(r"\d{4}-w\d{2}$", name[:-5]):
            raise Stop("data/weeks/%s does not hold week %s" % (name, name[:-5]))
        weeks.append(doc)
    return sorted(weeks, key=lambda d: (d["week"]["starts"], d["week"]["id"]))


def build(root):
    """-> {path relative to root: page text}. Pure apart from reading the data and the templates."""
    with open(os.path.join(SITE, "issue.tpl.html"), encoding="utf-8") as f:
        issue_tpl = f.read()
    with open(os.path.join(SITE, "archive.tpl.html"), encoding="utf-8") as f:
        archive_tpl = f.read()
    with open(os.path.join(SITE, "cards.tpl.html"), encoding="utf-8") as f:
        cards_tpl = f.read()
    weeks, out = load_weeks(root), {}
    if not weeks:
        raise Stop("no data/weeks/*.json under %s" % root)
    for i, doc in enumerate(weeks):
        out["w/%s/index.html" % doc["week"]["id"]] = issue_page(issue_tpl, doc, weeks[:i], "../../", "../")
        out["cards/%s/index.html" % doc["week"]["id"]] = cards_page(cards_tpl, issue_tpl, doc)
    out["index.html"] = issue_page(issue_tpl, weeks[-1], weeks[:-1], "", "w/")
    out["archive/index.html"] = archive_page(archive_tpl, issue_tpl, weeks)
    bad = ["site/%s: %s" % (n, p) for n, t in (("issue.tpl.html", issue_tpl), ("archive.tpl.html", archive_tpl), ("cards.tpl.html", cards_tpl)) for p in lint(t)]
    bad += ["%s: data key %s" % (path, m.group(0)) for path in sorted(out) for m in DATA_KEYS.finditer(out[path])]
    if bad:
        raise Stop("a page breaks a rule, nothing written\n  " + "\n  ".join(bad[:20]))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description="Build the site's pages from data/weeks/*.json.")
    ap.add_argument("--root", default=os.path.dirname(HERE), help="site root holding data/ and ics/ (default: the repo)")
    ap.add_argument("--check", action="store_true", help="write nothing; exit 1 if a build would change a file")
    args = ap.parse_args(argv)
    try:
        pages = build(args.root)
    except Stop as e:
        print("build: %s" % e, file=sys.stderr)
        return 2
    changed = []
    for path, text in sorted(pages.items()):
        full = os.path.join(args.root, path)
        new, old = text.encode("utf-8"), None
        if os.path.isfile(full):
            with open(full, "rb") as f:
                old = f.read()
        if new == old:
            continue
        changed.append(path)
        if not args.check:
            os.makedirs(os.path.dirname(full), exist_ok=True)
            with open(full, "wb") as f:
                f.write(new)
    for path in changed:
        print("%s %s" % ("would write" if args.check else "wrote", path))
    print("%d page(s) %s" % (len(changed), "out of date" if args.check else "written") if changed else "up to date")
    return 1 if args.check and changed else 0


if __name__ == "__main__":
    sys.exit(main())
