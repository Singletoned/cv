"""Build every CV version from content/base.yml plus content/<version>.yml.

Writes dist/<version>/Ed_Singleton_CV.{json,html,pdf,docx}, and copies the
default version to the repository root. Runs inside the Docker image (see
Makefile), which provides WeasyPrint's system libraries and pandoc.
"""

import copy
import json
import pathlib
import re
import shutil
import subprocess
import sys
from datetime import date

import jinja2
import yaml
from weasyprint import HTML

ROOT = pathlib.Path(__file__).resolve().parent.parent
CONTENT_DIR = ROOT / "content"
BASE_PATH = CONTENT_DIR / "base.yml"
TEMPLATE_DIR = ROOT / "templates"
DIST_DIR = ROOT / "dist"
DEFAULT_VERSION = "ai"
OUTPUT_STEM = "Ed_Singleton_CV"
OUTPUT_SUFFIXES = (".json", ".html", ".pdf", ".docx")
OVERLAY_KEYS = {"basics", "work", "drop_keywords", "extra_skills"}
REQUIRED_BASICS = ("label", "summary")
BULLET_KEY_PATTERN = re.compile(r"[a-z0-9_]+")


class ContentError(Exception):
    pass


def load_yaml(path):
    with path.open() as f:
        return yaml.safe_load(f)


def resolve_highlights(base_highlights, chosen, where):
    """Turn a base highlights list/mapping, plus an optional override list, into bullets."""
    if chosen is None:
        if isinstance(base_highlights, dict):
            return list(base_highlights.values())
        return list(base_highlights or [])
    named = base_highlights if isinstance(base_highlights, dict) else {}
    bullets = []
    for item in chosen:
        if item in named:
            bullets.append(named[item])
        elif BULLET_KEY_PATTERN.fullmatch(item):
            raise ContentError(
                f"{where}: unknown bullet name {item!r}; known names: {sorted(named)}"
            )
        else:
            bullets.append(item)
    return bullets


def apply_work(work, overrides, version):
    by_name = {job["name"]: job for job in work}
    unknown = set(overrides) - set(by_name)
    if unknown:
        raise ContentError(f"{version}: work overrides name unknown jobs {sorted(unknown)}")
    for job in work:
        override = overrides.get(job["name"], {})
        for key, value in override.items():
            if key != "highlights":
                job[key] = value
        where = f"{version}: {job['name']}"
        job["highlights"] = resolve_highlights(
            job.get("highlights"), override.get("highlights"), where
        )


def apply_skills(skills, drop_keywords, extra_skills, version):
    present = {kw for group in skills for kw in group["keywords"]}
    missing = set(drop_keywords) - present
    if missing:
        raise ContentError(f"{version}: drop_keywords not found in skills {sorted(missing)}")
    for group in skills:
        group["keywords"] = [kw for kw in group["keywords"] if kw not in drop_keywords]
    return skills + extra_skills


def merge(base, overlay, version):
    unknown = set(overlay) - OVERLAY_KEYS
    if unknown:
        raise ContentError(f"{version}: unknown top-level keys {sorted(unknown)}")
    cv = copy.deepcopy(base)
    cv["basics"].update(overlay.get("basics", {}))
    for key in REQUIRED_BASICS:
        if not cv["basics"].get(key):
            raise ContentError(f"{version}: basics.{key} must be set")
    apply_work(cv["work"], overlay.get("work", {}), version)
    cv["skills"] = apply_skills(
        cv["skills"],
        overlay.get("drop_keywords", []),
        overlay.get("extra_skills", []),
        version,
    )
    return cv


def format_date(value):
    if isinstance(value, str):
        return value
    return value.strftime("%b %Y")


def encode_json_value(value):
    if isinstance(value, date):
        return value.isoformat()
    raise TypeError(f"Object of type {value.__class__.__name__} is not JSON serializable")


def render_html(cv):
    env = jinja2.Environment(
        loader=jinja2.FileSystemLoader([TEMPLATE_DIR]),
        extensions=["pypugjs.ext.jinja.PyPugJSExtension"],
    )
    return env.get_template("template.pug").render(format_date=format_date, **cv)


def write_version(name, cv):
    out_dir = DIST_DIR / name
    out_dir.mkdir(parents=True)
    stem = out_dir / OUTPUT_STEM
    with stem.with_suffix(".json").open("w") as f:
        json.dump(cv, f, indent=2, default=encode_json_value)
        f.write("\n")
    html_path = stem.with_suffix(".html")
    html_path.write_text(render_html(cv))
    HTML(filename=str(html_path)).write_pdf(str(stem.with_suffix(".pdf")))
    subprocess.run(
        ["pandoc", str(html_path), "--from", "html", "--to", "docx",
         "--output", str(stem.with_suffix(".docx"))],
        check=True,
    )
    print(f"Built {out_dir.relative_to(ROOT)}")


def version_names():
    return sorted(p.stem for p in CONTENT_DIR.glob("*.yml") if p != BASE_PATH)


def main():
    names = version_names()
    if DEFAULT_VERSION not in names:
        raise ContentError(f"default version {DEFAULT_VERSION!r} not in {names}")
    base = load_yaml(BASE_PATH)
    # Merge every version before deleting anything, so a content error leaves dist/ intact.
    cvs = {name: merge(base, load_yaml(CONTENT_DIR / f"{name}.yml"), name) for name in names}
    if DIST_DIR.exists():
        shutil.rmtree(DIST_DIR)
    for name, cv in cvs.items():
        write_version(name, cv)
    for suffix in OUTPUT_SUFFIXES:
        source = DIST_DIR / DEFAULT_VERSION / f"{OUTPUT_STEM}{suffix}"
        shutil.copyfile(source, ROOT / f"{OUTPUT_STEM}{suffix}")
    print(f"Copied {DEFAULT_VERSION} to the repository root")


if __name__ == "__main__":
    sys.exit(main())
