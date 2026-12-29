# web

Cemoverse's public site: one issue a week of NYC shows. Static, served by GitHub Pages.

## How the site is built

The weekly export writes `data/` and `ics/` (schema `cemoverse-public/1`). One command turns that into pages:

    /usr/bin/python3 tools/build.py            # add --root DIR to build somewhere else, --check to only compare

It reads every `data/weeks/<week>.json` and writes:

- `w/<week>/index.html`: one page per week
- `index.html`: the newest week
- `archive/index.html`: every week, newest first

The build needs only the stock macOS Python 3.9 (standard library). It has no clock and sorts its output, so
running it twice on the same data changes nothing; `--check` exits 1 when a page is out of date. All links in the
pages are relative, so the site works under `/web/` and at a domain root.

- `site/issue.tpl.html` is the issue page (the Grain v3 design from `prototypes/v3/grain-v3.html`).
  `diff prototypes/v3/grain-v3.html site/issue.tpl.html` shows what the port changed.
- `site/archive.tpl.html` is the list of issues; it takes its tokens and type from the issue template.
- `tools/build.py` fills the templates. Its docstring lists, field by field, what goes from the export into a page.
  A module with no data (Cem's picks, the meetup note, albums, guides, earlier weeks) is left out of the page.
- The build stops, and writes nothing, if a template carries one of the words listed in `RULES`, or if a
  price or age field reaches a page. Show titles, names and notes are published as approved, never word-checked.
- Pages carry `<meta name="robots" content="noindex">` while `NOINDEX` in `tools/build.py` is `True`.

Tests: `/usr/bin/python3 -m unittest discover -s tools/tests` (the script syntax check needs `node`).

`prototypes/` holds the design prototypes and `tools/guide/` the guide page's build.
