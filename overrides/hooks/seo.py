"""MkDocs hook: data for the search engines and the AI assistants.

- Dates of each page, from git: first commit (`date_published`) and last commit
  (`date_modified`) of its Markdown file. They feed the `Article` structured data of
  overrides/main.html, the `<lastmod>` of overrides/sitemap.xml and the "updated" line
  shown under the page (`revision_date`, read by Material's partials/source-file.html;
  not on the home pages).
  The Docs workflow checks out the whole history (fetch-depth: 0); without git, or for a
  file not committed yet, the page simply has no date.
- Questions and answers of the FAQ (the `??? question` blocks), for its `FAQPage`
  structured data.
- `<!--email_off-->`: Cloudflare's Email Obfuscation would rewrite the `mailto:` links into
  `/cdn-cgi/l/email-protection` links that crawlers report as broken; these comments keep
  the addresses as written.
"""

import functools
import html
import logging
import re
import subprocess
from datetime import datetime

log = logging.getLogger("mkdocs.hooks.seo")

_MONTHS = {
    "fr": ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août",
           "septembre", "octobre", "novembre", "décembre"],
    "en": ["January", "February", "March", "April", "May", "June", "July", "August",
           "September", "October", "November", "December"],
}

_QUESTION = re.compile(
    r'<details class="question"[^>]*>\s*<summary>(.*?)</summary>(.*?)</details>', re.S)
_TAG = re.compile(r"<[^>]+>")


@functools.lru_cache(maxsize=None)
def _git_dates(path: str):
    """(first, last) commit dates of a file, ISO 8601; None outside a git checkout."""
    try:
        out = subprocess.run(
            ["git", "log", "--follow", "--format=%cI", "--", path],
            capture_output=True, text=True, check=True, timeout=30,
        ).stdout.split()
    except (OSError, subprocess.SubprocessError) as error:
        log.info("No git dates for %s: %s", path, error)
        return None
    return (out[-1], out[0]) if out else None


def _readable(iso: str, language: str) -> str:
    day = datetime.fromisoformat(iso)
    month = _MONTHS[language][day.month - 1]
    text = f"{day.day} {month} {day.year}" if language == "fr" else f"{month} {day.day}, {day.year}"
    return f'<time datetime="{iso}">{text}</time>'


def _text(fragment: str) -> str:
    return " ".join(html.unescape(_TAG.sub(" ", fragment)).split())


def on_page_markdown(markdown, page, **kwargs):
    dates = _git_dates(page.file.abs_src_path)
    if dates:
        language = "en" if page.file.src_uri.endswith(".en.md") else "fr"
        page.meta["date_published"], page.meta["date_modified"] = dates
        # Not under the home pages nor the pages kept out of search engines
        if page.file.src_uri not in ("index.md", "index.en.md") and not page.meta.get("noindex"):
            page.meta["revision_date"] = _readable(dates[1], language)
    return markdown


def on_page_content(content, page, **kwargs):
    faq = [{"question": _text(q), "answer": _text(a)} for q, a in _QUESTION.findall(content)]
    if faq:
        page.meta["faq"] = faq
    return content


def on_post_page(output, page, **kwargs):
    output = re.sub(r"(<body[^>]*>)", r"\1<!--email_off-->", output, count=1)
    return output.replace("</body>", "<!--/email_off--></body>", 1)
