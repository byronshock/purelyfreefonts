"""Build the static site from ``catalog-site.json`` into a directory.

The build is offline and deterministic: it makes no network request (tests run it under a
socket guard), reads no clock, and two builds of the same inputs are byte-identical.

Steps: validate the data (``tff_site.data``); take the views' labels, measures lines, order
and retired views from ``config/site.toml`` (``tff_site.views``: the owner's site rulings of
2026-10-07, ``view_labels_short``, and 2026-09-30, ``default_rank_project`` and
``overall_retired``; until a refresh carries them into the catalog, the page shows config's);
concatenate and hash the JS and CSS parts
(``tff_site.assets``): the page's script, the hopper's matcher module (named on ``#list`` but
never preloaded or loaded with the page: ``inventory_matcher_on_demand``) and the stylesheet;
write the list-index and details JSON; derive the hopper's match file
from ``names.json`` (``tff_site.matchfile``: the owner's ruling of 2026-10-22,
``inventory_match_data_site_build``) and write it as ``/assets/match.<h>.json``, named on
``#list`` but never preloaded; serve each ``preview`` SVG from
``specimens/`` next to the data file as ``/assets/specimens/<id>.<h>.svg``, checking its
sha256 and trimming it to the family's name (below); copy each ``font_file`` from the font
cache to ``/assets/fonts/<id>.<h>.<ext>``, and the interface font (``UI_FONTS``, from
``site/static/fonts/``) to ``/assets/ui/<stem>.<h>.woff2``; render the templates
(``site/templates``, Jinja2 with autoescape and StrictUndefined) and the pages
(``tff_site.pages``); write ``robots.txt``, ``sitemap.xml``, the static files and
``version.txt``. Output layout: site/CONTRACT.md, "Build output".

Pages. The list page ``/`` is ``index.html.j2``, rendered here with the ``list`` context of
site/CONTRACT.md section 3. Every other page comes from ``pages.page_contexts(doc)``, keyed by
URL path, and its template and file follow from the path:

- ``/about/`` -> ``about.html.j2`` -> ``about/index.html``
- ``/404.html`` -> ``404.html.j2`` -> ``404.html``; ``/robots.txt`` -> ``robots.txt.j2``

``/404.html``, ``/robots.txt`` and ``/sitemap.xml`` are rendered with a plain ``page`` context
when ``page_contexts`` leaves them out. Every page gets ``site``, ``page``, ``assets`` and
``build`` (section 3), plus ``urls``: the absolute URLs of the canonical pages, sorted by
path, for the sitemap.

The blog (``tff_site.blog``) adds ``/blog/``, ``/blog/<slug>/`` and ``/blog/feed.xml``, whose
templates and files ``blog.page_files`` names, and the posts' images, once a post is
published (with ``drafts``, drafts count); ``site.blog`` then turns on the Blog link.

Static files: exactly ``STATIC_FILES`` are copied from ``site/static/`` (section 2); anything
else there (``_src/``, drafts) never ships.

Specimens (the owner's site rulings of 2026-10-05, ``specimen_name_only_list`` and
``specimen_trim_served``): a row shows only the family's name. Until ``build/specimens`` is
redrawn names-only, a two-line specimen whose sha256 is pinned in ``trim.PINS_FILE`` is served
cut down to its name line (``trim.name_only``, moved left by its ``trim.SHIFTS`` entry), unless
the catalog flags the font ``specimen_name_only``; any other file is served as it is.

A row's ``specimen`` ``width`` and ``height`` are the size the no-script ``<img>`` shows at:
``SPEC_BOX_PX`` high (``--spec-h`` on wide screens), with the served SVG's aspect ratio. A font
with a Nerd Font build (``links.nerd``) gets the "Nerd Font available" tag among its badges
(the owner's site ruling of 2026-10-05, ``nerd_tag``); the catalog's ``nerd`` wording reaches
only the details payload, where the panel gives screen readers its label before the Nerd Font
build link and shows none of it (``details_nerd_box_dropped``, the same day).

The output is written to a sibling staging directory and swapped in at the end, so a failed
build leaves the previous site as it was. Only a directory that holds a previous build (a
``version.txt``), an empty one, or a new path is replaced.
"""

import hashlib
import os
import re
import shutil
import subprocess
import tempfile
from collections.abc import Mapping
from dataclasses import dataclass
from pathlib import Path
from typing import TYPE_CHECKING, Any

from tff_catalog import jsonio
from tff_site import assets, blog, data, fonts, matchfile, pages, trim, views

if TYPE_CHECKING:
    import jinja2

REPO_ROOT = Path(__file__).resolve().parents[2]
SITE_DIR = REPO_ROOT / "site"
DEFAULT_DATA = REPO_ROOT / "build" / "catalog-site.json"
DEFAULT_OUT = REPO_ROOT / "build" / "site"

SITE_NAME = "Purely Free Fonts"
BASE_URL = "https://purelyfreefonts.com"
# The live Stripe Payment Link in ops/DONATIONS.md's Facts table (M2 step 8). The link ships
# with the list release (AUTHORITY.md, Funding); None leaves out the nav's Tip Jar link
# (li#tip), the tip pitch that ends About's note (about.html.j2, #why-not-listed) and
# /privacy/'s Tips paragraph.
TIP_URL: str | None = "https://buy.stripe.com/dRm00beFeaJ307651Qf7i00"
# Page text for the list page and the fallback 404 page (owner approval: M2 step 7). Some
# fonts here need attribution, so the text claims "any personal or commercial use", as the
# list page's lead does, and never "no restrictions".
HOME_PAGE = {
    "path": "/",
    "title": "Purely Free Fonts: the most popular fonts free for personal and commercial use",
    "description": (
        "The most popular purely free fonts, ranked by public counts of use in websites, code "
        "and apps, and of installs. Free for any personal or commercial use."
    ),
    "canonical": True,
}
NOT_FOUND_PAGE = {
    "path": "/404.html",
    "title": "Page not found",
    "description": "There is no page at this address on Purely Free Fonts.",
    "canonical": False,
}
# Row badges (site/CONTRACT.md section 3), in this order. Kept short (owner ruling of
# 2026-09-30, filters_layout): the category already says "Monospace", every font is
# redistributable (Rule 3), "Comes with" names up to three systems, or two and a count of
# the rest, best-known first (comes_with_names_systems, comes_with_up_to_three), and
# "Pulled in by" is in the details panel.
BADGE_TEXT = {
    "variable": "Adjustable weight",  # owner ruling of 2026-09-30, variable_label
    "nerd": "Nerd Font available",  # owner's site ruling of 2026-10-05, nerd_tag
    "limited": "Limited accents",
    "attribution": "Credit required",
    "preinstalled": "Comes with {}",
    "new": "New",
}
UNRANKED_PREFIX = "Not ranked: "
# Copied from site/static/ to the site root (site/CONTRACT.md section 2).
STATIC_FILES = ("apple-touch-icon.png", "favicon.ico", "favicon.svg", "share.png", "wordmark.svg")
# The interface font (AUTHORITY.md, "Interface font"): (file in site/static/fonts/, style).
# Each is copied to /assets/ui/<stem>.<h>.woff2 and declared ahead of the CSS parts; the first
# is preloaded (site/CONTRACT.md section 6).
UI_FONT_FAMILY = "Arimo"
UI_FONTS = (("arimo.woff2", "normal"), ("arimo-italic.woff2", "italic"))
UI_FONT_WEIGHTS = "400 700"
# The deploy receiver accepts only these paths (site/CONTRACT.md section 2).
SAFE_PATH = re.compile(r"^([a-z0-9][a-z0-9._-]*/)*[a-z0-9][a-z0-9._-]*$")
COMMIT_PATTERN = re.compile(r"^[0-9a-f]{40}(-dirty)?$")
MAX_SVG_PX = 100_000  # a sanity bound on a specimen's size; also refuses inf and nan
# The specimen box height, --spec-h in site/css/00-tokens.css (site/CONTRACT.md section 6).
SPEC_BOX_PX = 64
VERSION_FILE = "version.txt"

_SVG_ROOT = re.compile(rb"<svg\b([^>]*)>", re.IGNORECASE)
_SVG_ATTR = re.compile(rb"([\w:.-]+)\s*=\s*(?:\"([^\"]*)\"|'([^']*)')")
# Scripts, event handlers, foreign HTML, and links anywhere but inside the file (href="#id").
_SVG_ACTIVE = re.compile(
    rb"<script|<foreignobject|\son[a-z]+\s*=|href\s*=\s*+(?![\"']#)", re.IGNORECASE
)
_PAGE_DIR = re.compile(r"^/([a-z0-9][a-z0-9-]*)/$")
_PAGE_FILE = re.compile(r"^/([a-z0-9][a-z0-9-]*\.[a-z0-9]+)$")


class BuildError(ValueError):
    """The build can't go on. ``errors`` holds one line per problem."""

    def __init__(self, errors: list[str]) -> None:
        self.errors = errors
        super().__init__(f"{len(errors)} problem(s); first: {errors[0] if errors else '-'}")


@dataclass(frozen=True, slots=True)
class BuildResult:
    """What a build wrote. ``version`` holds the ``version.txt`` fields."""

    out_dir: Path
    files: int
    version: dict[str, str]


@dataclass(frozen=True, slots=True)
class Specimen:
    """A served specimen: its hashed URL and its no-script ``<img>`` size in CSS pixels."""

    url: str
    width: int
    height: int


def build(
    data_path: Path = DEFAULT_DATA,
    out_dir: Path = DEFAULT_OUT,
    *,
    names_path: Path | None = None,
    fonts_dir: Path = fonts.DEFAULT_CACHE,
    commit: str | None = None,
    allow_dirty: bool = False,
    font_files: bool = True,
    site_dir: Path = SITE_DIR,
    drafts: bool = False,
    blog_dir: Path | None = None,
    site_config: Path = views.CONFIG_PATH,
) -> BuildResult:
    """Build the site into ``out_dir``, replacing its contents.

    ``commit`` defaults to ``git rev-parse HEAD`` of the repository; a dirty tree is refused
    unless ``allow_dirty``, which records ``<sha>-dirty``. With ``font_files=False`` no font
    file is copied and "Type your own text" is left out (for builds without the font cache).
    A missing or mismatching specimen or font file is an error, except a preview whose sha256
    is ``data.PLACEHOLDER_SHA256``, which is built as "Preview not available yet".
    Blog posts come from ``blog_dir`` (default ``site_dir/content/blog``); ``drafts``
    publishes posts marked ``draft: true`` too (the staging deploy). The views' labels and
    measures lines come from ``site_config`` (``tff_site.views``); a view it names that the
    catalog lacks, or the other way round, is an error. The hopper's match file comes from
    ``names_path``, by default the names file beside the catalog
    (``matchfile.default_names_path``), which must be of the catalog's run, and from the
    reviewed list beside it (``matchfile.match_file``).
    """
    data_path, out_dir, site_dir, fonts_dir = map(Path, (data_path, out_dir, site_dir, fonts_dir))
    doc, catalog_sha256 = _load_valid(data_path)
    if names_path is None:
        names_path = matchfile.default_names_path(data_path)
    names_path = Path(names_path)
    try:
        match = matchfile.match_file(doc, names_path)
    except matchfile.MatchFileError as exc:
        raise BuildError(exc.errors) from exc
    try:
        doc = views.apply(doc, views.load(site_config))
    except views.ConfigError as exc:
        raise BuildError(exc.errors) from exc
    posts = blog.load(
        site_dir / "content" / "blog" if blog_dir is None else blog_dir, drafts=drafts
    )
    if commit is None:
        commit = git_commit(REPO_ROOT, allow_dirty=allow_dirty)
    elif not COMMIT_PATTERN.fullmatch(commit):
        raise BuildError([f"commit {commit!r} is not 40 lowercase hex digits (optionally -dirty)"])
    target = _check_out_dir(
        out_dir, protected=(REPO_ROOT, site_dir, data_path.parent, names_path.parent, fonts_dir)
    )
    # A build without font files serves a catalog in which no font has one.
    site_doc = doc if font_files else {**doc, "fonts": [_no_file(f) for f in doc["fonts"]]}

    version = version_fields(
        commit,
        doc,
        catalog_sha256=catalog_sha256,
        names_sha256=match.names_sha256,
        reviewed_sha256=match.reviewed_sha256,
    )
    stage = _staging_dir(target)
    try:
        _write_site(
            stage, doc, site_doc, data_path.parent, fonts_dir, version, site_dir, posts, match.blob
        )
        files = _check_tree(stage)
        _swap(stage, target)
    except BaseException:
        shutil.rmtree(stage, ignore_errors=True)
        raise
    return BuildResult(out_dir=out_dir, files=files, version=version)


def git_commit(repo_root: Path = REPO_ROOT, *, allow_dirty: bool = False) -> str:
    """Return the 40-hex HEAD commit, with ``-dirty`` appended when allowed and dirty."""
    sha = _git(repo_root, "rev-parse", "--verify", "HEAD")
    if not re.fullmatch(r"[0-9a-f]{40}", sha):
        raise BuildError([f"git rev-parse HEAD gave {sha!r}, not a 40-hex commit"])
    if _git(repo_root, "status", "--porcelain", "--untracked-files=normal"):
        if not allow_dirty:
            raise BuildError(
                [f"{repo_root} has uncommitted changes; commit them or pass --allow-dirty"]
            )
        return f"{sha}-dirty"
    return sha


def version_txt(
    commit: str,
    doc: dict,
    *,
    names_sha256: str,
    reviewed_sha256: str,
    catalog_sha256: str | None = None,
) -> str:
    """Return ``version.txt``: commit, run_date, method_version, catalog_sha256, names_sha256,
    reviewed_sha256, schema.

    It never contains a build time, so rebuilding the same commit gives the same bytes.
    ``catalog_sha256`` is the sha256 of the ``catalog-site.json`` file, so
    ``sha256sum build/catalog-site.json`` matches the live site (design-m2 §5); the build
    passes the hash of the bytes it read. Without it, the hash of ``doc`` in the form
    Milestone 1's export writes (``jsonio.pretty_bytes``, as ``jsonio.dump``) is used.
    ``names_sha256`` and ``reviewed_sha256`` are the sha256 of the bytes of the names file and
    of the reviewed list beside it (of no bytes when there is none), from which the match file
    comes (``matchfile.match_file``; site/CONTRACT.md section 11).
    """
    return _version_text(
        version_fields(
            commit,
            doc,
            catalog_sha256=catalog_sha256,
            names_sha256=names_sha256,
            reviewed_sha256=reviewed_sha256,
        )
    )


def version_fields(
    commit: str,
    doc: Mapping[str, Any],
    *,
    names_sha256: str,
    reviewed_sha256: str,
    catalog_sha256: str | None = None,
) -> dict[str, str]:
    """Return the ``version.txt`` fields, in file order (see ``version_txt``)."""
    if catalog_sha256 is None:
        catalog_sha256 = hashlib.sha256(jsonio.pretty_bytes(doc)).hexdigest()
    hashes = {
        "catalog_sha256": catalog_sha256,
        "names_sha256": names_sha256,
        "reviewed_sha256": reviewed_sha256,
    }
    for name, value in hashes.items():
        if not re.fullmatch(r"[0-9a-f]{64}", value):
            raise ValueError(f"{name} {value!r} is not 64 hex digits")
    major = str(doc["schema_version"]).split(".", 1)[0]
    return {
        "commit": commit,
        "run_date": doc["run"]["date"],
        "method_version": doc["run"]["method_version"],
        **hashes,
        "schema": f"catalog-site/{major}",
    }


def site_context(*, blog_nav: Mapping[str, str] | None = None) -> dict[str, Any]:
    """The ``site`` context every page gets (site/CONTRACT.md section 3). ``blog_nav`` is
    ``blog.nav(posts)``: None until a post is published."""
    return {
        "name": SITE_NAME,
        "base_url": BASE_URL,
        "repo_url": data.REPO_URL,
        "feedback": {
            "issues_url": f"{data.REPO_URL}/issues/new/choose",
            "email": data.FEEDBACK_EMAIL,
            "mailto": f"mailto:{data.FEEDBACK_EMAIL}?subject=purelyfreefonts.com",
        },
        "tip_url": TIP_URL,
        "blog": None if blog_nav is None else dict(blog_nav),
    }


def rank_text(score: int, held: bool) -> str:
    """A ranked row's ``.rank`` text, as screen readers hear it: "Score 83 of 100", plus
    ", from one kind of source" for a held font (``data.SCORE_WORDS``)."""
    words = data.SCORE_WORDS
    return f"{words['before']}{score}{words['after']}{words['held'] if held else ''}"


def rank_cells(
    fonts_in_order: list[Mapping[str, Any]], key: str = data.DEFAULT_VIEW
) -> list[dict[str, Any]]:
    """Each row's rank cell in an unfiltered view, as ``View.compute`` gives it: the score
    (``data.display_score``), whether the bar is hollow (a font the two-source rule holds
    back, except in a view with a note, ``data.VIEW_NOTES``) and the cell's text; or, for an
    unranked font, "Not ranked: <reason>" and no score. Filters never change a score."""
    marks_held = key not in data.VIEW_NOTES
    cells: list[dict[str, Any]] = []
    for font in fonts_in_order:
        entry = font["ranks"][key]
        if entry["order"] is None:
            label = UNRANKED_PREFIX + data.UNRANKED_LABELS[entry["unranked"]]
            cells.append({"score": None, "held": False, "label": label})
            continue
        score = data.display_score(entry["score"])
        held = marks_held and entry["gate_held"]
        cells.append({"score": score, "held": held, "label": rank_text(score, held)})
    return cells


def svg_size(svg: bytes) -> tuple[int, int]:
    """Return a specimen's ``(width, height)`` in whole CSS pixels.

    It reads the root element's ``width`` and ``height`` (plain numbers or ``px``), else its
    ``viewBox``. A specimen with scripts, event handlers or links is refused.
    """
    if _SVG_ACTIVE.search(svg):
        raise ValueError("the SVG has a script, an event handler or a link")
    root = _SVG_ROOT.search(svg)
    if root is None:
        raise ValueError("no <svg> element")
    attrs = {m[0].lower(): m[1] or m[2] for m in _SVG_ATTR.findall(root.group(1))}
    try:
        width, height = _px(attrs[b"width"]), _px(attrs[b"height"])
    except KeyError, ValueError:
        box = attrs.get(b"viewbox", b"").replace(b",", b" ").split()
        if len(box) != 4:
            raise ValueError("no width and height, and no viewBox") from None
        width, height = float(box[2]), float(box[3])
    if not (0 < width < MAX_SVG_PX and 0 < height < MAX_SVG_PX):
        raise ValueError(f"size {width} x {height}")
    return max(1, round(width)), max(1, round(height))


# ---------------------------------------------------------------------------------- steps


def _load_valid(path: Path) -> tuple[dict[str, Any], str]:
    """Read, parse and validate the catalog; return it with the sha256 of the bytes read."""
    try:
        blob = path.read_bytes()
        doc = data.loads(blob)
    except (OSError, ValueError) as exc:  # ValueError: bad UTF-8 or JSON (``data.loads``)
        raise data.CatalogError([f"{path}: {exc}"]) from exc
    data.validate(doc)
    return doc, hashlib.sha256(blob).hexdigest()


def _version_text(fields: Mapping[str, str]) -> str:
    return "".join(f"{key}={value}\n" for key, value in fields.items())


def _no_file(font: Mapping[str, Any]) -> dict[str, Any]:
    return {**font, "font_file": None}


def _write_site(
    out: Path,
    doc: dict[str, Any],
    site_doc: dict[str, Any],
    data_dir: Path,
    fonts_dir: Path,
    version: Mapping[str, str],
    site_dir: Path,
    posts: list[blog.Post],
    match: bytes,
) -> None:
    commit = version["commit"]
    urls = assets.AssetManifest().urls
    js_dir = site_dir / "js"
    urls["app.js"] = assets.write_hashed(out, "app.js", assets.concat_js(js_dir).encode())
    # The hopper's parser and matcher: a module of their own, loaded only once a visitor's
    # list arrives (inventory_matcher_on_demand, 2026-10-23; site/CONTRACT.md section 5).
    matcher = assets.concat_js(js_dir, assets.MATCHER_PARTS).encode()
    urls["matcher.js"] = assets.write_hashed(out, "matcher.js", matcher)
    ui_fonts = _copy_ui_fonts(out, site_dir / "static" / "fonts")
    faces = [(ui_fonts[name], style) for name, style in UI_FONTS]
    css = assets.font_faces(UI_FONT_FAMILY, faces, UI_FONT_WEIGHTS)
    css += assets.concat_css(site_dir / "css")
    urls["style.css"] = assets.write_hashed(out, "style.css", css.encode())

    specimens, errors = _copy_specimens(out, site_doc, data_dir)
    font_assets, font_errors = _copy_fonts(out, site_doc, fonts_dir)
    errors += font_errors + _copy_static(out, site_dir / "static")
    if errors:
        raise BuildError(errors)

    index = data.list_index(site_doc, commit=commit)
    urls["list.json"] = assets.write_hashed(out, "list.json", jsonio.canonical_bytes(index))
    payload = data.details(site_doc, font_assets=font_assets)
    urls["details.json"] = assets.write_hashed(out, "details.json", jsonio.canonical_bytes(payload))
    urls["match.json"] = assets.write_hashed(out, "match.json", match)

    blog.write_images(out, posts)
    common = {
        "site": site_context(blog_nav=blog.nav(posts)),
        "assets": {
            "css": urls["style.css"],
            "js": urls["app.js"],
            "font": ui_fonts[UI_FONTS[0][0]],
        },
        "build": {"commit": commit, "run_date": doc["run"]["date"]},
    }
    list_context = _list_context(site_doc, specimens, urls)
    _render_pages(out, site_dir / "templates", doc, common, list_context, blog.page_contexts(posts))
    _write(out, VERSION_FILE, _version_text(version).encode())


def _list_context(
    doc: Mapping[str, Any], specimens: Mapping[str, Specimen], urls: Mapping[str, str]
) -> dict[str, Any]:
    views = [
        {k: v[k] for k in ("key", "label", "measures")} for v in doc["views"] if v["available"]
    ]
    if not views or views[0]["key"] != data.DEFAULT_VIEW:
        # The list opens on Projects (M2-D1, amended 2026-09-30: default_rank_project).
        raise BuildError(
            [f"the first available view must be {data.DEFAULT_VIEW!r} (M2-D1, amended 2026-09-30)"]
        )
    rows = _rows(doc, specimens)
    return {
        "views": views,
        "categories": [{"value": k, "label": v} for k, v in data.CATEGORY_LABELS.items()],
        # "No credit required" shows only while some font needs credit (license_filter).
        "credit_filter": any(f["license"]["attribution_required"] for f in doc["fonts"]),
        "systems_os": [{"value": k, "label": v} for k, v in data.OS_LABELS.items()],
        # The hopper's commands, one per system ("Make the list").
        "mine_commands": data.MINE_COMMANDS,
        "total": len(doc["fonts"]),
        "score_words": data.SCORE_WORDS,
        "index_url": urls["list.json"],
        "details_url": urls["details.json"],
        # The hopper's match file and matcher module: named on #list, never preloaded, and
        # loaded only once a visitor's list arrives (M3-D7 a, inventory_matcher_on_demand).
        "match_url": urls["match.json"],
        "matcher_url": urls["matcher.js"],
        "rows": rows,
    }


def _rows(doc: Mapping[str, Any], specimens: Mapping[str, Specimen]) -> list[dict[str, Any]]:
    systems = {s["id"]: (i, s["label"]) for i, s in enumerate(data.ordered_systems(doc["systems"]))}
    ordered = data.server_order(doc)
    rows = []
    for font, cell in zip(ordered, rank_cells(ordered), strict=True):
        spec = specimens.get(font["id"])
        primary = font["links"]["primary"]
        rows.append(
            {
                "id": font["id"],
                "family": font["family"],
                "label": cell["label"],
                "score": cell["score"],
                "held": cell["held"],
                # The owner's site ruling of 2026-09-26 (list_layout): an unranked row puts
                # its "Not ranked: <reason>" label on a line of its own (li.font.is-unranked).
                "unranked": cell["score"] is None,
                "category_label": data.CATEGORY_LABELS[data.site_category(font)],
                "license_name": font["license"]["name"],
                "badges": _badges(font, systems),
                "specimen": None
                if spec is None
                else {"url": spec.url, "width": spec.width, "height": spec.height},
                "fallback": None if spec else ("failed" if font["preview_ok"] else "license"),
                "download": {"url": primary["url"], "label": data.destination_name(primary)},
            }
        )
    return rows


def _badges(
    font: Mapping[str, Any], systems: Mapping[str, tuple[int, str]]
) -> list[dict[str, str]]:
    shown = {
        "variable": font["formats"]["variable"],
        "nerd": font["links"]["nerd"] is not None,
        "limited": font["latin"]["coverage"] == "basic",
        "attribution": font["license"]["attribution_required"],
        "new": "too_new" in font["flags"],
    }
    details = {"preinstalled": comes_with(font, systems)}
    badges = []
    for key, text in BADGE_TEXT.items():
        if key in details:
            if details[key]:
                badges.append({"key": key, "text": text.format(details[key])})
        elif shown[key]:
            badges.append({"key": key, "text": text})
    return badges


def comes_with(font: Mapping[str, Any], systems: Mapping[str, tuple[int, str]]) -> str:
    """The row's "Comes with" text: the label of each system that ships the font, in the
    order of ``systems`` (place, label), which ``data.ordered_systems`` sets, best-known first.
    Up to ``data.COMES_WITH_UP_TO`` (three) are named, as in "Ubuntu, CachyOS, EndeavourOS";
    past that, two and a count of the rest: "Ubuntu, Fedora Workstation and 4 more". The
    details panel names every one (comes_with_names_systems, comes_with_up_to_three)."""
    ids = sorted({item["system"] for item in font["preinstalled_on"]}, key=lambda s: systems[s][0])
    names = [systems[s][1] for s in ids]
    if len(names) <= data.COMES_WITH_UP_TO:
        return ", ".join(names)
    named = data.COMES_WITH_UP_TO - 1
    return f"{', '.join(names[:named])} and {len(names) - named} more"


def _copy_specimens(
    out: Path, doc: Mapping[str, Any], data_dir: Path
) -> tuple[dict[str, Specimen], list[str]]:
    found: dict[str, Specimen] = {}
    errors: list[str] = []
    for font in sorted(doc["fonts"], key=lambda f: f["id"]):
        if not data.has_specimen(font):
            continue
        preview = font["preview"]
        src = data_dir / preview["path"]
        where = f"{font['id']}: specimen {src}"
        try:
            blob = src.read_bytes()
        except OSError as exc:
            errors.append(f"{where}: {exc.strerror or exc}")
            continue
        digest = hashlib.sha256(blob).hexdigest()
        if digest != preview["sha256"]:
            errors.append(f"{where}: sha256 is {digest}, the catalog says {preview['sha256']}")
            continue
        try:
            if digest in trim.pinned() and "specimen_name_only" not in font["flags"]:
                blob = trim.name_only(blob, trim.SHIFTS.get(digest, 0))
            width, height = svg_size(blob)
        except ValueError as exc:
            errors.append(f"{where}: {exc}")
            continue
        url = assets.write_hashed(out, f"specimens/{font['id']}.svg", blob)
        shown = max(1, round(width * SPEC_BOX_PX / height))
        found[font["id"]] = Specimen(url=url, width=shown, height=SPEC_BOX_PX)
    return found, errors


def _copy_fonts(
    out: Path, doc: Mapping[str, Any], fonts_dir: Path
) -> tuple[dict[str, str], list[str]]:
    found: dict[str, str] = {}
    errors: list[str] = []
    for font in sorted(doc["fonts"], key=lambda f: f["id"]):
        wanted = font["font_file"]
        if wanted is None:
            continue
        src = fonts.cache_path(wanted["sha256"], fonts_dir)
        where = f"{font['id']}: font file {src}"
        try:
            blob = src.read_bytes()
        except FileNotFoundError:
            errors.append(f"{where}: not cached; run tff-site fetch-fonts or pass --no-font-files")
            continue
        except OSError as exc:
            errors.append(f"{where}: {exc.strerror or exc}")
            continue
        digest = hashlib.sha256(blob).hexdigest()
        if len(blob) != wanted["size"] or digest != wanted["sha256"]:
            errors.append(
                f"{where}: {len(blob)} bytes with sha256 {digest}, "
                f"the catalog says {wanted['size']} bytes with {wanted['sha256']}"
            )
            continue
        found[font["id"]] = assets.write_hashed(out, f"fonts/{font['id']}.{wanted['format']}", blob)
    return found, errors


def _copy_ui_fonts(out: Path, fonts_dir: Path) -> dict[str, str]:
    """Copy ``UI_FONTS`` to ``/assets/ui/`` and return each file's URL by name."""
    missing = [name for name, _ in UI_FONTS if not (fonts_dir / name).is_file()]
    if missing:
        raise BuildError(
            [f"{fonts_dir}: missing {', '.join(missing)} (site/static/_src/make_ui_font.py)"]
        )
    return {
        name: assets.write_hashed(out, f"ui/{name}", (fonts_dir / name).read_bytes())
        for name, _ in UI_FONTS
    }


def _copy_static(out: Path, static_dir: Path) -> list[str]:
    missing = [name for name in STATIC_FILES if not (static_dir / name).is_file()]
    if missing:
        return [f"{static_dir}: missing {', '.join(missing)}"]
    for name in STATIC_FILES:
        _write(out, name, (static_dir / name).read_bytes())
    return []


def _render_pages(
    out: Path,
    templates: Path,
    doc: Mapping[str, Any],
    common: Mapping[str, Any],
    list_context: Mapping[str, Any],
    blog_contexts: Mapping[str, Mapping[str, Any]],
) -> None:
    contexts: dict[str, Mapping[str, Any]] = {"/": {"page": HOME_PAGE, "list": list_context}}
    for path, context in pages.page_contexts(dict(doc)).items():
        if path in contexts:
            raise BuildError([f"pages.page_contexts: {path} is the list page"])
        contexts[path] = context
    for path, context in blog_contexts.items():
        if path in contexts:
            raise BuildError([f"blog.page_contexts: {path} is another page's path"])
        contexts[path] = context
    contexts.setdefault(NOT_FOUND_PAGE["path"], {"page": NOT_FOUND_PAGE})
    for path in ("/robots.txt", "/sitemap.xml"):
        contexts.setdefault(path, {"page": _plain_page(path)})
    urls = [
        BASE_URL + path
        for path, context in sorted(contexts.items())
        if context.get("page", {}).get("canonical")
    ]
    env = _environment(templates)
    for path, context in sorted(contexts.items()):
        template, target = _page_files(path)
        text = env.get_template(template).render({**common, "urls": urls, **context})
        _write(out, target, text.encode("utf-8"))


def _plain_page(path: str) -> dict[str, Any]:
    return {"path": path, "title": SITE_NAME, "description": "", "canonical": False}


def _page_files(path: str) -> tuple[str, str]:
    """Return ``(template, output file)`` for a page's URL path (see the module docstring)."""
    if blog_files := blog.page_files(path):
        return blog_files
    if path == "/":
        return "index.html.j2", "index.html"
    if match := _PAGE_DIR.fullmatch(path):
        return f"{match[1]}.html.j2", f"{match[1]}/index.html"
    if match := _PAGE_FILE.fullmatch(path):
        return f"{match[1]}.j2", match[1]
    raise BuildError([f"pages.page_contexts: unsupported page path {path!r}"])


def _environment(templates: Path) -> jinja2.Environment:
    # Imported here so `tff-site --help` stays fast.
    import jinja2

    return jinja2.Environment(
        loader=jinja2.FileSystemLoader(templates),
        autoescape=True,
        undefined=jinja2.StrictUndefined,
        trim_blocks=True,
        lstrip_blocks=True,
        keep_trailing_newline=True,
        auto_reload=False,
    )


# ------------------------------------------------------------------------ files and git


def _write(out: Path, rel: str, blob: bytes) -> None:
    path = out / rel
    if path.exists():
        raise BuildError([f"{rel} is written twice"])
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(blob)


def _px(value: bytes) -> float:
    return float(value.strip().removesuffix(b"px"))


def _check_out_dir(out_dir: Path, *, protected: tuple[Path, ...]) -> Path:
    target = out_dir.resolve()
    for keep in protected:
        kept = Path(keep).resolve()
        if target == kept or target in kept.parents:
            raise BuildError([f"refusing to replace {out_dir}: it holds {keep}"])
    if target.exists():
        if not target.is_dir():
            raise BuildError([f"{out_dir} is not a directory"])
        if any(target.iterdir()) and not (target / VERSION_FILE).is_file():
            raise BuildError(
                [f"refusing to replace {out_dir}: it isn't empty and holds no {VERSION_FILE}"]
            )
    return target


def _staging_dir(target: Path) -> Path:
    target.parent.mkdir(parents=True, exist_ok=True)
    stage = Path(tempfile.mkdtemp(prefix=f".{target.name}-", suffix=".tmp", dir=target.parent))
    stage.chmod(0o755)  # mkdtemp makes it 0700; the site is served as is
    return stage


def _check_tree(root: Path) -> int:
    count = 0
    bad = []
    for path in sorted(root.rglob("*")):
        rel = path.relative_to(root).as_posix()
        if path.is_symlink() or not (path.is_file() or path.is_dir()):
            bad.append(f"{rel}: not a regular file or directory")
        elif not SAFE_PATH.fullmatch(rel):
            bad.append(f"{rel}: path breaks the deploy receiver's rule")
        elif path.is_file():
            count += 1
    if bad:
        raise BuildError(bad)
    return count


def _swap(stage: Path, target: Path) -> None:
    if not target.exists():
        stage.rename(target)
        return
    old = target.with_name(f".{target.name}-old-{os.getpid()}")
    shutil.rmtree(old, ignore_errors=True)
    target.rename(old)
    stage.rename(target)
    shutil.rmtree(old)


def _git(repo_root: Path, *args: str) -> str:
    # GIT_OPTIONAL_LOCKS=0: `git status` must not refresh the index, which other processes
    # may be using.
    env = {**os.environ, "GIT_OPTIONAL_LOCKS": "0"}
    try:
        proc = subprocess.run(
            ["git", "-C", str(repo_root), *args],
            capture_output=True,
            text=True,
            env=env,
            check=False,
        )
    except FileNotFoundError as exc:
        raise BuildError(["git is not installed; pass --commit"]) from exc
    if proc.returncode != 0:
        detail = proc.stderr.strip() or f"exit status {proc.returncode}"
        raise BuildError([f"git {' '.join(args)}: {detail}; pass --commit"])
    return proc.stdout.strip()
