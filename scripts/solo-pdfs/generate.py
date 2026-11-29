"""
Unified generator for all 6 Solo programmes across all 6 website languages (36 PDFs + 36 Hugo pages).
Uses the exact Caravelle della musica visual design system for visual stability across the site.
"""

import asyncio
import base64
from pathlib import Path
from playwright.async_api import async_playwright

from data_common import LANGUAGES, UI, build_solo_html
from data_programs_1 import PROGRAMS_PART_1
from data_programs_2 import PROGRAMS_PART_2

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"
OUT = ROOT / "output"
OUT.mkdir(exist_ok=True)
REPO_ROOT = ROOT.parent.parent
STATIC_PDF_DIR = REPO_ROOT / "static" / "programs" / "originals"
CONTENT_DIR = REPO_ROOT / "content"

ALL_PROGRAMS = PROGRAMS_PART_1 + PROGRAMS_PART_2


def img_b64(name: str) -> str:
    path = ASSETS / name
    data = path.read_bytes()
    ext = path.suffix.lstrip(".")
    if ext == "jpg":
        ext = "jpeg"
    return f"data:image/{ext};base64,{base64.b64encode(data).decode()}"


def _yaml_escape(s: str) -> str:
    return s.replace("\\", "\\\\").replace('"', '\\"')


def _shortcode_attr(s: str) -> str:
    return s.replace('"', "&quot;")


def write_hugo_page(prog: dict, lang: str) -> Path:
    lp = prog["langs"][lang]
    ui = UI[lang]
    slug = prog["slug"]
    pdf_url = f"/programs/originals/{slug}_{lang}.pdf"
    about_heading = ui["about_heading"].capitalize()
    # Keep proper title casing per language for the webpage heading (CSS uppercases it cleanly)
    heading_map = {
        "it": "In merito al programma",
        "en": "About the programme",
        "es": "Acerca del programa",
        "fr": "À propos du programme",
        "ca": "Sobre el programa",
        "de": "Über das Programm",
    }
    about_heading = heading_map[lang]

    body_paras = "\n\n".join(lp["about_paragraphs"])
    if lp.get("about_author"):
        body_paras += f'\n\n*{lp["about_author"]}*'

    md = f"""---
title: "{_yaml_escape(lp['title'])}"
description: "{_yaml_escape(lp['description'])}"
group: "Solo"
weight: {prog['weight']}
image: "{prog['web_image']}"
pdf: "{pdf_url}"
---

{{{{< program_pdf_sheet
    image="{prog['web_image']}"
    alt="{_shortcode_attr(lp['title'])}"
    title="{_shortcode_attr(lp['title'])}"
    subtitle="{_shortcode_attr(lp['subtitle'])}"
    ensemble="Pedro Alcàcer Doria — {_shortcode_attr(lp['instruments'])}"
    heading="{_shortcode_attr(about_heading)}"
    footer="{_shortcode_attr(lp['footer'])}"
>}}}}

{body_paras}

{{{{< /program_pdf_sheet >}}}}

{{{{< program_download pdf="{pdf_url}" >}}}}
"""
    md_path = CONTENT_DIR / lang / "programs" / f"{slug}.md"
    md_path.write_text(md, encoding="utf-8")
    return md_path


async def main() -> None:
    STATIC_PDF_DIR.mkdir(parents=True, exist_ok=True)
    portrait_b64 = img_b64("pedro-portrait.jpg")
    cover_cache = {prog["slug"]: img_b64(prog["asset"]) for prog in ALL_PROGRAMS}

    async with async_playwright() as p:
        try:
            browser = await p.chromium.launch(headless=True, channel="chrome")
        except Exception:
            browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()

        for prog in ALL_PROGRAMS:
            slug = prog["slug"]
            cover_b64 = cover_cache[slug]
            for lang in LANGUAGES:
                html = build_solo_html(prog, lang, cover_b64, portrait_b64)
                html_path = OUT / f"{slug}_{lang}.html"
                html_path.write_text(html, encoding="utf-8")

                pdf_path = STATIC_PDF_DIR / f"{slug}_{lang}.pdf"
                await page.goto(f"file://{html_path.resolve()}", wait_until="networkidle")
                await page.evaluate("() => document.fonts.ready")
                await page.wait_for_timeout(150)
                await page.pdf(
                    path=str(pdf_path),
                    format="A4",
                    landscape=False,
                    print_background=True,
                    display_header_footer=False,
                    margin={"top": "0", "right": "0", "bottom": "0", "left": "0"},
                )

                write_hugo_page(prog, lang)
            print(f"Generated 6 PDFs + 6 Hugo pages for {slug}")

        await browser.close()


if __name__ == "__main__":
    asyncio.run(main())
