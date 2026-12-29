"""Tests for tools/build.py. Run: /usr/bin/python3 -m unittest discover -s tools/tests"""
import copy
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import build  # noqa: E402

FIXTURE = os.path.join(HERE, "fixtures", "site")
W53 = "w/2026-w53/index.html"
MODULE_IDS = ("picks", "cal", "meetup", "albums", "guides", "archive")


def run(root, *args):
    out = io.StringIO()
    with redirect_stdout(out), redirect_stderr(out):
        code = build.main(["--root", root] + list(args))
    return code, out.getvalue()


def read(root, path):
    with open(os.path.join(root, path), encoding="utf-8") as f:
        return f.read()


def page_data(page):
    return json.loads(re.search(r"window\.CMV_DATA = (.*);\n", page).group(1))


def scripts(page):
    return re.findall(r"<script>(.*?)</script>", page, flags=re.S)


def earlier_week(doc):
    """A week before the fixture's, made from it, with every optional module switched on."""
    d = copy.deepcopy(doc)
    d["week"].update(id="2026-w52", starts="2026-12-21", ends="2026-12-27", label="December 21–27, 2026",
                     inks={"combo": 4}, days={})
    for e in d["events"]:
        e["date"] = "2026-12-22"
    first, second = d["events"][0], d["events"][1]
    first["owner_pick"] = True
    second["status"] = "cancelled"
    slug = first["artists"][0]["slug"]
    d["artists"][slug]["moved_up"] = {"venue": "Barbès", "year": 2026}
    d["meetup"] = {"event_id": first["id"], "meet_time": "19:30", "note": "Come say hi."}
    d["guides"] = [{"id": "all", "title": "Every issue", "href": "/archive/"}]
    d["albums"] = [{"id": "a", "artist": "An artist", "title": "A record", "label": "A label", "year_original": 2017,
                    "blurb": "Start with side two.", "links": {"official": "https://example.com/"}}]
    return d


class SiteCase(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.root = os.path.join(self.tmp, "site")
        shutil.copytree(FIXTURE, self.root)
        self.addCleanup(shutil.rmtree, self.tmp)

    def add_earlier_week(self):
        with open(os.path.join(self.root, "data", "weeks", "2026-w53.json"), encoding="utf-8") as f:
            doc = earlier_week(json.load(f))
        with open(os.path.join(self.root, "data", "weeks", "2026-w52.json"), "w", encoding="utf-8") as f:
            json.dump(doc, f, ensure_ascii=False)

    def pages(self):
        return {p: read(self.root, p) for p in build.build(self.root)}


class BuildFromSample(SiteCase):
    def test_writes_issue_root_and_archive(self):
        code, out = run(self.root)
        self.assertEqual(code, 0, out)
        for path in (W53, "index.html", "archive/index.html"):
            self.assertTrue(os.path.isfile(os.path.join(self.root, path)), path)
        page = read(self.root, W53)
        self.assertIn("<title>Cemoverse · Week 53 · December 28, 2026–January 3, 2027</title>", page)
        lede = page_data(page)["week"]["lede"]
        self.assertIn('<meta name="description" content="%s">' % build.html.escape(lede), page)
        self.assertIn('<meta property="og:title" content="Cemoverse · Week 53 · December 28, 2026–January 3, 2027">', page)
        self.assertIn('<meta property="og:description" content="%s">' % build.html.escape(lede), page)
        self.assertIn('href="../w/2026-w53/"', read(self.root, "archive/index.html"))
        self.assertEqual(len(page_data(page)["events"]), 6)

    def test_root_is_the_newest_issue(self):
        self.add_earlier_week()
        run(self.root)
        self.assertEqual(page_data(read(self.root, "index.html"))["week"]["id"], "2026-w53")
        listed = re.findall(r'href="\.\./w/([^/]+)/"', read(self.root, "archive/index.html"))
        self.assertEqual(listed, ["2026-w53", "2026-w52"])

    def test_second_build_changes_nothing(self):
        run(self.root)
        before = {p: os.stat(os.path.join(self.root, p)).st_mtime_ns for p in build.build(self.root)}
        code, out = run(self.root)
        self.assertEqual((code, out.strip()), (0, "up to date"))
        self.assertEqual(before, {p: os.stat(os.path.join(self.root, p)).st_mtime_ns for p in before})

    def test_check_reports_a_stale_page_and_writes_nothing(self):
        self.assertEqual(run(self.root, "--check")[0], 1)
        self.assertFalse(os.path.exists(os.path.join(self.root, "index.html")))
        run(self.root)
        self.assertEqual(run(self.root, "--check")[0], 0)
        with open(os.path.join(self.root, W53), "a", encoding="utf-8") as f:
            f.write("\n")
        code, out = run(self.root, "--check")
        self.assertEqual(code, 1)
        self.assertIn("would write " + W53, out)

    def test_noindex_is_one_switch(self):
        run(self.root)
        for path in build.build(self.root):
            self.assertEqual(read(self.root, path).count(build.ROBOTS), 1, path)
        self.addCleanup(setattr, build, "NOINDEX", build.NOINDEX)
        build.NOINDEX = False
        for path, page in build.build(self.root).items():
            self.assertNotIn("robots", page, path)


class Rules(SiteCase):
    def test_templates_pass_every_rule_and_pages_carry_no_price_or_age_field(self):
        for name in ("issue.tpl.html", "archive.tpl.html"):
            with open(os.path.join(build.SITE, name), encoding="utf-8") as f:
                self.assertEqual(build.lint(f.read()), [], name)
        self.add_earlier_week()
        run(self.root)
        for path, page in self.pages().items():
            self.assertIsNone(build.DATA_KEYS.search(page), path)
            self.assertNotIn("@@", page, path)
            self.assertNotIn("<!--", page, path)

    def test_lint_catches_listed_words_prices_and_ages(self):
        bad = ["a spider wrote this", "ask the AI", "two agents", "a bot", "the model", "her persona", "the board",
               "our shortlist", "the registry", "curation notes", "tickets $25", "€ 30 on the door", '"free":false',
               '"price_max":20', "21+ only", "18 and over", "all ages", '"age_limit":21']
        for text in bad:
            self.assertTrue(build.lint("<p>%s</p>" % text), text)
        fine = ["keyboard and air", "a weekly short list", "0.21+vec2(3.1)", "(week + 8) % 20 + 20", "$('#cal')",
                "Kush Abadey — Emilio Modeste", "free jazz at 9:00 and 11:00 PM"]
        for text in fine:
            self.assertEqual(build.lint(text), [], text)

    def test_an_act_named_like_a_listed_word_still_publishes(self):
        """The word list is for our own templates. Show data is never word-checked: the copy was approved upstream."""
        path = os.path.join(self.root, "data", "weeks", "2026-w53.json")
        with open(path, encoding="utf-8") as f:
            doc = json.load(f)
        doc["events"][0]["title"] = "Spider Model with DJ Agent"
        with open(path, "w", encoding="utf-8") as f:
            json.dump(doc, f)
        code, out = run(self.root)
        self.assertEqual(code, 0, out)
        self.assertIn("Spider Model with DJ Agent", self.pages()["index.html"])

    def test_moved_up_on_a_show_artist_reaches_the_page(self):
        path = os.path.join(self.root, "data", "weeks", "2026-w53.json")
        with open(path, encoding="utf-8") as f:
            doc = json.load(f)
        ev = next(e for e in doc["events"] if e.get("artists") and e["artists"][0].get("slug") in doc["artists"])
        ev["artists"][0]["moved_up"] = {"venue": "Close Up", "year": 2026, "tier": 2}
        with open(path, "w", encoding="utf-8") as f:
            json.dump(doc, f)
        code, out = run(self.root)
        self.assertEqual(code, 0, out)
        page = self.pages()["index.html"]
        self.assertIn('"moved_up":{"venue":"Close Up","year":2026}', page.replace(": ", ":").replace(", ", ","))
        self.assertNotIn('"tier"', page)

    def test_only_listed_fields_reach_the_page(self):
        """The only prose about shows is the lede, the day notes and each event's note; no price or age field."""
        path = os.path.join(self.root, "data", "weeks", "2026-w53.json")
        with open(path, encoding="utf-8") as f:
            doc = json.load(f)
        doc["events"][0].update(description="LEAK-1", context="LEAK-2", price={"min": 1}, age="LEAK-3")
        doc["week"]["summary"] = "LEAK-4"
        doc["artists"][sorted(doc["artists"])[0]]["bio"] = "LEAK-5"
        doc["blurb"] = "LEAK-6"
        with open(path, "w", encoding="utf-8") as f:
            json.dump(doc, f)
        run(self.root)
        page = read(self.root, W53)
        self.assertNotIn("LEAK", page)
        data = page_data(page)
        self.assertEqual(set(data), {"published", "week", "events", "artists", "archive", "albums"})
        self.assertEqual(set(data["week"]), {"id", "starts", "ends", "label", "lede", "days"})
        allowed = {"id", "title", "date", "time", "doors", "time_tbd", "venue", "artists", "genres", "note",
                   "owner_pick", "ticket_url", "info_url", "ics"}
        for e in data["events"]:
            self.assertLessEqual(set(e), allowed)
            self.assertEqual(e["note"], next(x["note"] for x in doc["events"] if x["id"] == e["id"]))
        for a in data["artists"].values():
            self.assertEqual(set(a), {"name", "appearances"})
        self.assertEqual({d: n["text"] for d, n in data["week"]["days"].items()},
                         {d: n["text"] for d, n in doc["week"]["days"].items()})

    def test_modules_without_data_leave_no_markup(self):
        run(self.root)
        page = read(self.root, W53)
        for name in MODULE_IDS:
            self.assertNotIn('id="%s"' % name, page, name)
        for heading in ("Cem’s picks</h2>", "Albums of the week</h2>", "Guides</h2>", "Previous transmissions</h2>"):
            self.assertNotIn(heading, page)
        self.assertIn("This week</h2>", page)
        data = page_data(page)
        self.assertNotIn("meetup", data)
        self.assertNotIn("guides", data)
        self.assertFalse(any("moved_up" in a for a in data["artists"].values()))
        self.assertEqual(page.count('class="brk"'), 1)

    def test_modules_with_data_are_kept(self):
        self.add_earlier_week()
        run(self.root)
        page = read(self.root, "w/2026-w52/index.html")
        for name in ("picks", "cal", "meetup", "albums", "guides"):
            self.assertIn('id="%s"' % name, page, name)
        self.assertNotIn('id="archive"', page)  # nothing came before it
        data = page_data(page)
        self.assertEqual(len(data["events"]), 5)  # the cancelled show is left out
        self.assertEqual(sum("moved_up" in a for a in data["artists"].values()), 1)
        self.assertEqual(data["guides"][0]["href"], "../../archive/")
        self.assertIn('id="archive"', read(self.root, W53))

    def test_ink_pair_comes_from_the_data_when_set(self):
        self.add_earlier_week()
        run(self.root)
        self.assertEqual(page_data(read(self.root, "w/2026-w52/index.html"))["week"]["inks"], {"combo": 4})
        newest = page_data(read(self.root, W53))
        self.assertNotIn("inks", newest["week"])  # falls back to the week-number rotation
        self.assertEqual(newest["archive"][0]["inks"], {"combo": 4})
        page = read(self.root, W53)
        self.assertIn("CUR.inks", page)
        self.assertIn("[?&]combo=", page)


class Links(SiteCase):
    def local_links(self, path, page):
        static = re.sub(r"<script>.*?</script>", "", page, flags=re.S)
        links = re.findall(r'(?:href|src)="([^"]*)"', static)
        if "window.CMV_DATA" in page:
            data = page_data(page)
            links += [e["ics"] for e in data["events"]] + [a["href"] for a in data["archive"]]
            links += [g["href"] for g in data.get("guides", [])]
        return [x for x in links if not re.match(r"[a-z][a-z0-9+.-]*:|#", x)]

    def test_relative_links_resolve_to_files(self):
        self.add_earlier_week()
        run(self.root)
        seen = 0
        for path, page in self.pages().items():
            for link in self.local_links(path, page):
                self.assertFalse(link.startswith("/"), "%s: %s is not relative" % (path, link))
                target = os.path.normpath(os.path.join(self.root, os.path.dirname(path), link.split("#")[0]))
                self.assertTrue(target.startswith(self.root), "%s: %s leaves the site" % (path, link))
                if os.path.isdir(target):
                    target = os.path.join(target, "index.html")
                self.assertTrue(os.path.isfile(target), "%s: %s has no file" % (path, link))
                seen += 1
        self.assertGreater(seen, 20)

    def test_no_root_absolute_paths_in_script(self):
        run(self.root)
        for js in scripts(read(self.root, W53))[1:]:
            self.assertIsNone(re.search(r"""['"]/(?:ics|w|data|archive)/""", js))


@unittest.skipUnless(shutil.which("node"), "node is not installed")
class Script(SiteCase):
    def test_page_script_parses(self):
        self.add_earlier_week()
        run(self.root)
        for path, page in self.pages().items():
            for i, js in enumerate(scripts(page)):
                name = os.path.join(self.tmp, "s%d.js" % i)
                with open(name, "w", encoding="utf-8") as f:
                    f.write(js)
                r = subprocess.run(["node", "--check", name], capture_output=True, text=True)
                self.assertEqual(r.returncode, 0, "%s script %d: %s" % (path, i, r.stderr))


if __name__ == "__main__":
    unittest.main()
