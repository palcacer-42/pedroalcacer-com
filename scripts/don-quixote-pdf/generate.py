"""
Generate 'Don Quixote — L’ingegnosa erranza nella musica del Siglo de Oro' (Sensus)
programme PDFs (5-page A4 portrait, Caravelle/Solo/BTEB steel-blue design system)
and Hugo Markdown pages across all 6 website languages (it, en, es, de, fr, ca).
"""

import asyncio
import base64
from pathlib import Path
from playwright.async_api import async_playwright

from data_it_en_es import DATA_PART_1
from data_de_fr_ca import DATA_PART_2

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"
OUT = ROOT / "output"
OUT.mkdir(exist_ok=True)
REPO_ROOT = ROOT.parent.parent
STATIC_PDF_DIR = REPO_ROOT / "static" / "programs" / "originals"
CONTENT_DIR = REPO_ROOT / "content"

SLUG = "don-quixote"
WEB_IMAGE = "/images/programs/don-quixote.jpg"
WEIGHT = 4

LANGUAGES = ["it", "en", "es", "de", "fr", "ca"]
DATA = {**DATA_PART_1, **DATA_PART_2}

ACCENT = "#2d7196"
TEXT = "#1f2429"
TEXT_MUTED = "#4a5560"
ROW_ALT = "#f4f6f8"
RULE_DOTTED = "#c4cdd5"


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


def build_html(lang: str, images: dict[str, str]) -> str:
    d = DATA[lang]
    total_pages = 5

    def header_html(page_num: int) -> str:
        label = d["page_of"].format(n=page_num, total=total_pages)
        return f"""
        <div class="page-header">
          <div class="page-num">{label}</div>
          <div class="top-rule"></div>
        </div>"""

    footer_left = d["footer"]

    def footer_html() -> str:
        return f"""
        <div class="page-footer">
          <div class="bottom-rule"></div>
          <div class="footer-row">
            <span class="footer-label">{footer_left}</span>
            <span class="footer-site">www.pedroalcacer.com</span>
          </div>
        </div>"""

    musicians_html = "\n".join(
        f'<div class="musician-row"><span class="m-name">{name}</span> — <span class="m-role">{role}</span></div>'
        for name, role in d["musicians"]
    )

    prog_rows = []
    for sec in d["sections"]:
        prog_rows.append(
            f'<tr class="sec-row"><td colspan="2"><span class="sec-label">{sec["title"]}</span></td></tr>'
        )
        for idx, (composer, piece) in enumerate(sec["items"]):
            row_cls = "alt" if idx % 2 == 0 else "plain"
            prog_rows.append(
                f'<tr class="item-row {row_cls}">'
                f'<td class="col-piece"><span class="bullet">•</span><span>{composer}</span></td>'
                f'<td class="col-source">{piece}</td>'
                f"</tr>"
            )
    prog_table_html = "\n".join(prog_rows)

    about_paras_html = "\n".join(f"<p>{p}</p>" for p in d["about_paras"])

    def artist_card_html(artist: dict) -> str:
        photo_cls = "artist-photo is-wide" if artist["img"] == "pedro-alcacer.jpg" else "artist-photo"
        return f"""
      <div class="artist-card">
        <div class="{photo_cls}">
          <img src="{images[artist['img']]}" alt="{artist['name']}">
        </div>
        <div class="artist-card-head">
          <span class="artist-name">{artist['name']}</span>
          <span class="artist-role">{artist['role']}</span>
        </div>
        <div class="artist-bio">{artist['bio']}</div>
        <div class="clear"></div>
      </div>"""

    artists_page4 = "\n".join(artist_card_html(a) for a in d["artists"][:2])
    artists_page5 = "\n".join(artist_card_html(a) for a in d["artists"][2:])

    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="UTF-8">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=EB+Garamond:ital,wght@0,400;0,500;0,600;0,700;1,400;1,500&family=Raleway:ital,wght@0,200;0,300;0,400;0,500;0,600;0,700;1,300;1,400&display=swap" rel="stylesheet">
<style>
  * {{ margin: 0; padding: 0; box-sizing: border-box; }}
  html, body {{
    width: 210mm;
    background: #ffffff;
    color: {TEXT};
    font-family: 'Raleway', 'Helvetica Neue', Arial, sans-serif;
    -webkit-font-smoothing: antialiased;
  }}

  @page {{
    size: A4 portrait;
    margin: 0;
  }}

  .page {{
    width: 210mm;
    height: 297mm;
    padding: 13mm 20mm 15mm 20mm;
    background: #ffffff;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    page-break-after: always;
    break-after: page;
    overflow: hidden;
    position: relative;
  }}
  .page:last-child {{
    page-break-after: auto;
    break-after: auto;
  }}

  /* Header & Footer — unified Caravelle / Solo / BTEB steel-blue design system */
  .page-header {{
    flex: 0 0 auto;
    margin-bottom: 4.5mm;
  }}
  .page-num {{
    text-align: right;
    font-size: 8.5pt;
    font-weight: 500;
    color: {TEXT_MUTED};
    margin-bottom: 2.2mm;
    letter-spacing: 0.02em;
  }}
  .top-rule {{
    height: 2.6pt;
    background: {ACCENT};
    width: 100%;
  }}

  .page-body {{
    flex: 1 1 auto;
    display: flex;
    flex-direction: column;
    overflow: hidden;
  }}

  .page-footer {{
    flex: 0 0 auto;
    margin-top: 3.5mm;
  }}
  .bottom-rule {{
    height: 0.9pt;
    background: {ACCENT};
    width: 100%;
    margin-bottom: 2.2mm;
  }}
  .footer-row {{
    display: flex;
    justify-content: space-between;
    align-items: baseline;
  }}
  .footer-label {{
    font-family: 'EB Garamond', Georgia, serif;
    font-size: 11pt;
    font-weight: 700;
    color: #3c434a;
    letter-spacing: 0.01em;
  }}
  .footer-site {{
    font-family: 'Raleway', sans-serif;
    font-size: 8.2pt;
    font-weight: 500;
    color: {ACCENT};
    letter-spacing: 0.02em;
  }}

  /* PAGE 1: COVER */
  .cover-body {{
    align-items: center;
    justify-content: center;
    padding-bottom: 4mm;
  }}
  .artwork-frame {{
    max-width: 162mm;
    border: 0.9pt solid #2f353b;
    padding: 2mm;
    background: #ffffff;
    box-shadow: 0 1px 4px rgba(0, 0, 0, 0.06);
  }}
  .artwork-frame img {{
    display: block;
    max-width: 158mm;
    max-height: 106mm;
    width: auto;
    height: auto;
    object-fit: contain;
  }}
  .cover-title {{
    font-family: 'Raleway', sans-serif;
    font-weight: 200;
    font-size: 31pt;
    letter-spacing: 0.08em;
    color: #2c343c;
    margin-top: 7.5mm;
    margin-bottom: 2.8mm;
    text-align: center;
    line-height: 1.1;
  }}
  .cover-subtitle {{
    font-size: 11.4pt;
    font-weight: 500;
    color: {TEXT};
    text-align: center;
    max-width: 152mm;
    line-height: 1.38;
    margin-bottom: 2.4mm;
  }}
  .cover-texts {{
    font-family: 'EB Garamond', Georgia, serif;
    font-size: 10.6pt;
    font-style: italic;
    color: {TEXT_MUTED};
    text-align: center;
    margin-bottom: 2.4mm;
  }}
  .cover-composers {{
    font-family: 'EB Garamond', Georgia, serif;
    font-size: 10.4pt;
    font-style: italic;
    color: {ACCENT};
    text-align: center;
    letter-spacing: 0.01em;
    max-width: 152mm;
    margin-bottom: 7mm;
  }}
  .cover-artist-block {{
    text-align: center;
    padding-top: 5mm;
    border-top: 0.7pt dotted {RULE_DOTTED};
    min-width: 118mm;
  }}
  .cover-ensemble {{
    font-size: 11.8pt;
    font-weight: 700;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    color: #1a2026;
    margin-bottom: 2.8mm;
  }}
  .musician-row {{
    font-size: 9.6pt;
    line-height: 1.55;
    color: #36404a;
  }}
  .musician-row .m-name {{
    font-weight: 600;
    color: #1c2228;
  }}
  .musician-row .m-role {{
    font-style: italic;
  }}

  /* PAGE 2: PROGRAMME */
  .prog-body {{
    justify-content: flex-start;
    padding-top: 1mm;
  }}
  .prog-header {{
    text-align: center;
    margin-bottom: 3.2mm;
  }}
  .prog-heading {{
    font-family: 'Raleway', sans-serif;
    font-weight: 300;
    font-size: 17pt;
    letter-spacing: 0.08em;
    color: #2f3740;
    margin-bottom: 1.5mm;
  }}
  .prog-title {{
    font-size: 9.8pt;
    font-weight: 700;
    letter-spacing: 0.04em;
    text-transform: uppercase;
    color: #1c2228;
    display: inline-block;
    border-bottom: 1.1pt solid #1c2228;
    padding-bottom: 0.4mm;
    margin-bottom: 1.4mm;
  }}
  .prog-subtitle {{
    font-size: 9.4pt;
    font-style: italic;
    color: #3b444d;
  }}
  .prog-table {{
    width: 100%;
    border-collapse: collapse;
    margin-top: 0.5mm;
  }}
  .prog-table td {{
    vertical-align: top;
  }}
  .sec-row td {{
    padding: 2.5mm 2mm 1mm 1mm;
    border-bottom: 0.7pt solid #8a98a6;
  }}
  .sec-row:first-child td {{
    padding-top: 0.6mm;
  }}
  .sec-label {{
    font-size: 8.4pt;
    font-weight: 600;
    letter-spacing: 0.05em;
    text-transform: uppercase;
    color: {ACCENT};
  }}
  .item-row td {{
    padding: 1.55mm 2.2mm;
    border-bottom: 0.55pt dotted {RULE_DOTTED};
    line-height: 1.28;
  }}
  .item-row.alt td {{
    background: {ROW_ALT};
  }}
  .col-piece {{
    width: 48%;
    font-size: 8.7pt;
    font-weight: 700;
    color: #1c2228;
    border-right: 0.5pt solid #dde3e9;
  }}
  .col-piece .bullet {{
    display: inline-block;
    width: 3mm;
    color: {ACCENT};
    font-weight: 700;
  }}
  .col-source {{
    width: 52%;
    font-size: 8.6pt;
    font-weight: 400;
    font-style: italic;
    color: #2f3740;
  }}
  .prog-links-box {{
    margin-top: auto;
    padding-top: 3mm;
    border-top: 0.6pt dotted {RULE_DOTTED};
    text-align: center;
  }}
  .instruments-note {{
    font-size: 8.3pt;
    color: {TEXT_MUTED};
    line-height: 1.42;
    font-style: italic;
  }}

  /* PAGE 3: ABOUT THE PROGRAMME & SENSUS */
  .about-body {{
    justify-content: space-between;
    padding-top: 3.5mm;
    padding-left: 0.5mm;
    padding-right: 0.5mm;
  }}
  .about-heading {{
    font-family: 'EB Garamond', Georgia, serif;
    font-size: 13.5pt;
    font-weight: 700;
    letter-spacing: 0.04em;
    color: #182026;
    display: inline-block;
    border-bottom: 1.1pt solid #182026;
    padding-bottom: 0.6mm;
    margin-bottom: 4.5mm;
  }}
  .about-prose {{
    font-family: 'EB Garamond', Georgia, serif;
    font-size: 11.1pt;
    line-height: 1.5;
    color: #1f252b;
    text-align: justify;
    hyphens: auto;
  }}
  .about-prose p {{
    margin-bottom: 3.8mm;
  }}
  .sensus-box {{
    margin-top: 3mm;
    padding: 4.2mm 5mm;
    border-left: 2.4pt solid {ACCENT};
    background: {ROW_ALT};
  }}
  .sensus-box-title {{
    font-family: 'EB Garamond', Georgia, serif;
    font-size: 12pt;
    font-weight: 700;
    color: {ACCENT};
    margin-bottom: 1.8mm;
  }}
  .sensus-box-text {{
    font-family: 'Raleway', sans-serif;
    font-size: 9.1pt;
    line-height: 1.52;
    color: #262e36;
    text-align: justify;
    hyphens: auto;
  }}

  /* PAGES 4–5: ARTISTS & BIOGRAPHIES */
  .bio-body {{
    justify-content: space-between;
    padding-top: 3.5mm;
  }}
  .bio-section-title {{
    font-family: 'EB Garamond', Georgia, serif;
    font-size: 13pt;
    font-weight: 700;
    letter-spacing: 0.04em;
    color: #182026;
    display: inline-block;
    border-bottom: 1.1pt solid #182026;
    padding-bottom: 0.6mm;
    margin-bottom: 5.5mm;
  }}
  .artist-card {{
    margin-bottom: 7mm;
    padding-bottom: 6mm;
    border-bottom: 0.6pt dotted {RULE_DOTTED};
  }}
  .artist-card:last-child {{
    border-bottom: none;
    margin-bottom: 0;
    padding-bottom: 0;
  }}
  .artist-photo {{
    float: right;
    width: 31mm;
    margin: 0.5mm 0 2.5mm 5mm;
    border: 0.7pt solid #2f353b;
    padding: 1.2mm;
    background: #ffffff;
    box-shadow: 0 1px 4px rgba(0, 0, 0, 0.08);
  }}
  .artist-photo.is-wide {{
    width: 46mm;
  }}
  .artist-photo img {{
    display: block;
    width: 100%;
    height: auto;
  }}
  .artist-card-head {{
    margin-bottom: 2.2mm;
  }}
  .artist-name {{
    font-family: 'EB Garamond', Georgia, serif;
    font-size: 12.8pt;
    font-weight: 700;
    letter-spacing: 0.02em;
    color: #182026;
    margin-right: 2.5mm;
  }}
  .artist-role {{
    font-size: 9.2pt;
    font-style: italic;
    color: {ACCENT};
    font-weight: 600;
  }}
  .artist-bio {{
    font-family: 'Raleway', sans-serif;
    font-size: 9.25pt;
    line-height: 1.54;
    color: #20262c;
    text-align: justify;
    hyphens: auto;
  }}
  .clear {{
    clear: both;
  }}
  .contact-block {{
    text-align: right;
    font-family: 'Raleway', sans-serif;
    font-size: 8.6pt;
    line-height: 1.58;
    color: #262e36;
    margin-top: 2mm;
    padding-top: 3mm;
    border-top: 0.6pt dotted {RULE_DOTTED};
  }}
  .contact-name {{
    font-style: italic;
    font-weight: 600;
    letter-spacing: 0.03em;
    color: #141a20;
  }}
</style>
</head>
<body>

<!-- PAGE 1: COVER -->
<section class="page">
  {header_html(1)}
  <div class="page-body cover-body">
    <div class="artwork-frame">
      <img src="{images['don-quixote-ensemble.jpg']}" alt="{d['web_title']}">
    </div>
    <h1 class="cover-title">{d["cover_title"]}</h1>
    <div class="cover-subtitle">{d["cover_subtitle"]}</div>
    <div class="cover-texts">{d["cover_texts"]}</div>
    <div class="cover-composers">{d["cover_composers"]}</div>
    <div class="cover-artist-block">
      <div class="cover-ensemble">{d["cover_ensemble"]}</div>
      {musicians_html}
    </div>
  </div>
  {footer_html()}
</section>

<!-- PAGE 2: PROGRAMME -->
<section class="page">
  {header_html(2)}
  <div class="page-body prog-body">
    <div class="prog-header">
      <div class="prog-heading">{d["prog_heading"]}</div>
      <div><span class="prog-title">{d["prog_title"]}</span></div>
      <div class="prog-subtitle">{d["prog_subtitle"]}</div>
    </div>
    <table class="prog-table">
      {prog_table_html}
    </table>
    <div class="prog-links-box">
      <div class="instruments-note">
        <strong>{d["instruments_note_label"]}:</strong> {d["instruments_detail"]}
      </div>
    </div>
  </div>
  {footer_html()}
</section>

<!-- PAGE 3: ABOUT THE PROGRAMME & SENSUS -->
<section class="page">
  {header_html(3)}
  <div class="page-body about-body">
    <div>
      <div><h2 class="about-heading">{d["about_heading"]}</h2></div>
      <div class="about-prose">
        {about_paras_html}
      </div>
    </div>
    <div class="sensus-box">
      <div class="sensus-box-title">{d["sensus_heading"]}</div>
      <div class="sensus-box-text">{d["sensus_bio"]}</div>
    </div>
  </div>
  {footer_html()}
</section>

<!-- PAGE 4: ARTISTS I -->
<section class="page">
  {header_html(4)}
  <div class="page-body bio-body">
    <div>
      <div><h2 class="bio-section-title">{d["bio_heading"]}</h2></div>
      {artists_page4}
    </div>
  </div>
  {footer_html()}
</section>

<!-- PAGE 5: ARTISTS II & CONTACT -->
<section class="page">
  {header_html(5)}
  <div class="page-body bio-body">
    <div>
      <div><h2 class="bio-section-title">{d["bio_heading"]}</h2></div>
      {artists_page5}
    </div>
    <div class="contact-block">
      <span class="contact-name">SENSUS &amp; PEDRO ALCÀCER DORIA</span><br>
      {d["contact_city"]}<br>
      www.pedroalcacer.com &nbsp;|&nbsp; E-mail: management@pedroalcacer.com
    </div>
  </div>
  {footer_html()}
</section>

</body>
</html>
"""


def write_hugo_page(lang: str) -> Path:
    d = DATA[lang]
    pdf_url = f"/programs/originals/{SLUG}_{lang}.pdf"

    musicians_yaml = "\n".join(f'  - "{_yaml_escape(m)}"' for m in d["web_musicians"])

    prog_lines = []
    for sec in d["sections"]:
        prog_lines.append(f"**{sec['title']}**")
        for composer, piece in sec["items"]:
            prog_lines.append(f"- **{composer}** — *{piece}*")
        prog_lines.append("")

    ensemble_lines = [
        d["sensus_bio"],
        "",
        *[f"- **{name}** — {role}" for name, role in d["musicians"]],
    ]

    parts = [
        f"*{d['cover_texts']}*",
        f"*{d['cover_composers']}*",
        *d["about_paras"],
        f"### {d['web_prog_heading']}",
        "\n".join(prog_lines).strip(),
        f"### {d['web_ensemble_heading']}",
        "\n".join(ensemble_lines).strip(),
    ]
    body_md = "\n\n".join(parts)

    md = f"""---
title: "{_yaml_escape(d['web_title'])}"
description: "{_yaml_escape(d['web_description'])}"
group: "Ensemble"
weight: {WEIGHT}
image: "{WEB_IMAGE}"
pdf: "{pdf_url}"
musicians:
{musicians_yaml}
---

{{{{< program_pdf_sheet
    image="{WEB_IMAGE}"
    alt="{_shortcode_attr(d['web_title'])}"
    title="{_shortcode_attr(d['cover_title'])}"
    subtitle="{_shortcode_attr(d['cover_subtitle'])}"
    ensemble="{_shortcode_attr(d['web_ensemble_line'])}"
    heading="{_shortcode_attr(d['web_about_heading'])}"
    footer="{_shortcode_attr(d['footer'])}"
>}}}}

{body_md}

{{{{< /program_pdf_sheet >}}}}

{{{{< program_download pdf="{pdf_url}" >}}}}
"""
    md_path = CONTENT_DIR / lang / "programs" / f"{SLUG}.md"
    md_path.write_text(md, encoding="utf-8")
    return md_path


async def main() -> None:
    STATIC_PDF_DIR.mkdir(parents=True, exist_ok=True)
    images = {
        name: img_b64(name)
        for name in [
            "don-quixote-ensemble.jpg",
            "marianne-gubri.jpg",
            "pedro-alcacer.jpg",
            "rosita-ippolito.jpg",
            "marco-muzzati.jpg",
        ]
    }

    async with async_playwright() as p:
        try:
            browser = await p.chromium.launch(headless=True, channel="chrome")
        except Exception:
            browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()

        for lang in LANGUAGES:
            html = build_html(lang, images)
            html_path = OUT / f"{SLUG}_{lang}.html"
            html_path.write_text(html, encoding="utf-8")

            pdf_path = STATIC_PDF_DIR / f"{SLUG}_{lang}.pdf"
            await page.goto(f"file://{html_path.resolve()}", wait_until="networkidle")
            await page.evaluate("() => document.fonts.ready")
            await page.wait_for_timeout(150)

            overflows = await page.evaluate("""() => {
                const res = [];
                document.querySelectorAll('section.page').forEach((sec, idx) => {
                    const body = sec.querySelector('.page-body');
                    if (body && body.scrollHeight > body.clientHeight + 2) {
                        res.push({page: idx + 1, scrollH: body.scrollHeight, clientH: body.clientHeight});
                    }
                });
                return res;
            }""")
            if overflows:
                print(f"WARNING [{lang}] overflow detected: {overflows}")
            else:
                print(f"OK [{lang}] zero overflow across all 5 pages")

            await page.pdf(
                path=str(pdf_path),
                format="A4",
                landscape=False,
                print_background=True,
                display_header_footer=False,
                margin={"top": "0", "right": "0", "bottom": "0", "left": "0"},
            )
            write_hugo_page(lang)
            print(f"Generated PDF + Hugo page for {SLUG} [{lang}]")

        await browser.close()


if __name__ == "__main__":
    asyncio.run(main())
