"""
Generate 'EXCHANGE! — Reisewege der Musik im 17. Jahrhundert (Barocktrompeten Ensemble Berlin)'
programme PDFs (6-page A4 portrait, Caravelle/Solo steel-blue design system) and Hugo Markdown pages
across all 6 website languages (it, en, es, fr, ca, de).
"""

import asyncio
import base64
from pathlib import Path
from playwright.async_api import async_playwright

from data_de_en_es import DATA_PART_1
from data_it_fr_ca import DATA_PART_2

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"
OUT = ROOT / "output"
OUT.mkdir(exist_ok=True)
REPO_ROOT = ROOT.parent.parent
STATIC_PDF_DIR = REPO_ROOT / "static" / "programs" / "originals"
CONTENT_DIR = REPO_ROOT / "content"

SLUG = "exchange-musik-der-schuetz-zeit"
WEB_IMAGE = "/images/programs/bteb-exchange.jpg"
WEIGHT = 3
YT_PLAYLIST_URL = "https://www.youtube.com/playlist?list=PLPj-gv-_dxs8E2WywPIf1v-GwTYNgcpvT"
BTEB_SOURCE_URL = "https://bteb.de/exchange---musik-der-schuetz-zeit.html"

LANGUAGES = ["de", "en", "es", "it", "fr", "ca"]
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


def build_html(lang: str, ensemble_b64: str, schuetz_b64: str) -> str:
    d = DATA[lang]
    total_pages = 7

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
            <span class="footer-site">www.bteb.de &nbsp;·&nbsp; www.pedroalcacer.com</span>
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
        for idx, (piece, source) in enumerate(sec["items"]):
            row_cls = "alt" if idx % 2 == 0 else "plain"
            prog_rows.append(
                f'<tr class="item-row {row_cls}">'
                f'<td class="col-piece"><span class="bullet">•</span><span>{piece}</span></td>'
                f'<td class="col-source">{source}</td>'
                f"</tr>"
            )
    prog_table_html = "\n".join(prog_rows)

    intro_paras = "\n".join(f"<p>{p}</p>" for p in d["about_intro"])
    schuetz_page3 = "\n".join(f"<p>{p}</p>" for p in d["schuetz_part1"][:3])
    schuetz_page4_top = "\n".join(f"<p>{p}</p>" for p in d["schuetz_part1"][3:] + d["schuetz_part2"])
    schuetz_p3 = "\n".join(f"<p>{p}</p>" for p in d["schuetz_part3"])
    habsburg_paras = "\n".join(f"<p>{p}</p>" for p in d["habsburg_paras"])
    brass_page5 = "\n".join(f"<p>{p}</p>" for p in d["brass_paras"][:2])
    brass_page6 = "\n".join(f"<p>{p}</p>" for p in d["brass_paras"][2:])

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

  /* Header & Footer — unified Caravelle / Solo steel-blue design system */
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
    max-height: 110mm;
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
    margin-top: 8.5mm;
    margin-bottom: 3.2mm;
    text-align: center;
    line-height: 1.1;
  }}
  .cover-subtitle {{
    font-size: 11.2pt;
    font-weight: 500;
    color: {TEXT};
    text-align: center;
    max-width: 152mm;
    line-height: 1.42;
    margin-bottom: 3.2mm;
  }}
  .cover-composers {{
    font-family: 'EB Garamond', Georgia, serif;
    font-size: 11pt;
    font-style: italic;
    color: {ACCENT};
    text-align: center;
    letter-spacing: 0.02em;
    margin-bottom: 8mm;
  }}
  .cover-artist-block {{
    text-align: center;
    padding-top: 5.5mm;
    border-top: 0.7pt dotted {RULE_DOTTED};
    min-width: 118mm;
  }}
  .cover-ensemble {{
    font-size: 12pt;
    font-weight: 700;
    letter-spacing: 0.06em;
    text-transform: uppercase;
    color: #1a2026;
    margin-bottom: 3mm;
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
    padding-top: 2mm;
  }}
  .prog-header {{
    text-align: center;
    margin-bottom: 4.5mm;
  }}
  .prog-heading {{
    font-family: 'Raleway', sans-serif;
    font-weight: 300;
    font-size: 18pt;
    letter-spacing: 0.08em;
    color: #2f3740;
    margin-bottom: 2mm;
  }}
  .prog-title {{
    font-size: 10.6pt;
    font-weight: 700;
    letter-spacing: 0.04em;
    text-transform: uppercase;
    color: #1c2228;
    display: inline-block;
    border-bottom: 1.2pt solid #1c2228;
    padding-bottom: 0.5mm;
    margin-bottom: 1.8mm;
  }}
  .prog-subtitle {{
    font-size: 10pt;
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
    padding: 4.2mm 2mm 1.8mm 1mm;
    border-bottom: 0.8pt solid #8a98a6;
  }}
  .sec-row:first-child td {{
    padding-top: 1mm;
  }}
  .sec-label {{
    font-size: 9.4pt;
    font-weight: 600;
    letter-spacing: 0.05em;
    text-transform: uppercase;
    color: #2c343c;
    border-bottom: 0.8pt solid #3c444d;
    padding-bottom: 0.3mm;
  }}
  .item-row td {{
    padding: 2.3mm 2.6mm;
    border-bottom: 0.65pt dotted {RULE_DOTTED};
    line-height: 1.35;
  }}
  .item-row.alt td {{
    background: {ROW_ALT};
  }}
  .col-piece {{
    width: 41%;
    font-size: 9.2pt;
    font-weight: 700;
    color: #1c2228;
    border-right: 0.5pt solid #dde3e9;
  }}
  .col-piece .bullet {{
    display: inline-block;
    width: 3.3mm;
    color: {ACCENT};
    font-weight: 700;
  }}
  .col-source {{
    width: 59%;
    font-size: 8.6pt;
    font-weight: 400;
    color: #2f3740;
  }}
  .prog-links-box {{
    margin-top: auto;
    padding-top: 3.5mm;
    border-top: 0.6pt dotted {RULE_DOTTED};
    text-align: center;
  }}
  .instruments-note {{
    font-size: 8.4pt;
    color: {TEXT_MUTED};
    line-height: 1.45;
    margin-bottom: 2.2mm;
    font-style: italic;
  }}
  .prog-ext-links {{
    font-size: 8.3pt;
    color: {ACCENT};
    line-height: 1.5;
  }}
  .prog-ext-links a {{
    color: {ACCENT};
    text-decoration: none;
    font-weight: 600;
  }}

  /* PAGES 3–6: EDITORIAL ESSAY */
  .about-body {{
    padding-top: 4.5mm;
    padding-left: 0.5mm;
    padding-right: 0.5mm;
  }}
  .about-heading {{
    font-family: 'EB Garamond', Georgia, serif;
    font-size: 13.2pt;
    font-weight: 700;
    letter-spacing: 0.04em;
    color: #182026;
    display: inline-block;
    border-bottom: 1.1pt solid #182026;
    padding-bottom: 0.6mm;
    margin-bottom: 4.5mm;
  }}
  .sub-heading {{
    font-family: 'EB Garamond', Georgia, serif;
    font-size: 12.2pt;
    font-weight: 700;
    color: {ACCENT};
    letter-spacing: 0.01em;
    margin-top: 4.2mm;
    margin-bottom: 2.5mm;
  }}
  .sub-heading.first {{
    margin-top: 0.5mm;
  }}
  .about-prose {{
    font-family: 'EB Garamond', Georgia, serif;
    font-size: 10.35pt;
    line-height: 1.43;
    color: #1f252b;
    text-align: justify;
    hyphens: auto;
  }}
  .about-prose.relaxed {{
    font-size: 10.65pt;
    line-height: 1.47;
  }}
  .about-prose p {{
    margin-bottom: 2.65mm;
  }}
  .about-prose.relaxed p {{
    margin-bottom: 3.1mm;
  }}
  .schuetz-float {{
    float: right;
    width: 31mm;
    margin: 0.8mm 0 2.5mm 4.5mm;
    border: 0.7pt solid #2f353b;
    padding: 1.2mm;
    background: #ffffff;
    box-shadow: 0 1px 4px rgba(0, 0, 0, 0.08);
  }}
  .schuetz-float img {{
    display: block;
    width: 100%;
    height: auto;
  }}
  .schuetz-caption {{
    font-family: 'Raleway', sans-serif;
    font-size: 6.8pt;
    color: {TEXT_MUTED};
    text-align: center;
    margin-top: 1mm;
    font-style: italic;
  }}
  .schuetz-quote {{
    margin: 2.2mm 0 3.2mm 0;
    padding: 2.2mm 3.6mm;
    border-left: 2pt solid {ACCENT};
    background: {ROW_ALT};
    font-family: 'EB Garamond', Georgia, serif;
    font-size: 9.9pt;
    font-style: italic;
    line-height: 1.42;
    color: #25303a;
    text-align: justify;
  }}
  .about-author {{
    margin-top: 4.5mm;
    font-family: 'EB Garamond', Georgia, serif;
    font-size: 11pt;
    font-style: italic;
    font-weight: 600;
    color: {TEXT_MUTED};
    text-align: right;
  }}

  /* PAGE 6: BIOGRAPHIES & CONTACT */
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
    margin-bottom: 4.5mm;
  }}
  .bio-card {{
    margin-bottom: 5mm;
  }}
  .bio-card-head {{
    margin-bottom: 1.8mm;
  }}
  .bio-name {{
    font-family: 'EB Garamond', Georgia, serif;
    font-size: 12.2pt;
    font-weight: 700;
    letter-spacing: 0.03em;
    color: #182026;
    margin-right: 3mm;
  }}
  .bio-role {{
    font-size: 9.2pt;
    font-style: italic;
    color: {ACCENT};
    font-weight: 500;
  }}
  .bio-text {{
    font-family: 'Raleway', sans-serif;
    font-size: 9pt;
    line-height: 1.5;
    color: #20262c;
    text-align: justify;
    hyphens: auto;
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
      <img src="{ensemble_b64}" alt="{d['web_title']}">
    </div>
    <h1 class="cover-title">{d["cover_title"]}</h1>
    <div class="cover-subtitle">{d["cover_subtitle"]}</div>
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
      <div class="prog-ext-links">
        <a href="{YT_PLAYLIST_URL}">{d["youtube_cta_label"]}</a> &nbsp;|&nbsp;
        <a href="{BTEB_SOURCE_URL}">www.bteb.de</a>
      </div>
    </div>
  </div>
  {footer_html()}
</section>

<!-- PAGE 3: ABOUT THE PROGRAMME (INTRO + HEINRICH SCHÜTZ I) -->
<section class="page">
  {header_html(3)}
  <div class="page-body about-body">
    <div><h2 class="about-heading">{d["about_heading"]}</h2></div>
    <div class="about-prose">
      {intro_paras}
      <h3 class="sub-heading">{d["schuetz_heading"]}</h3>
      <div class="schuetz-float">
        <img src="{schuetz_b64}" alt="Heinrich Schütz">
        <div class="schuetz-caption">Heinrich Schütz (1585–1672)</div>
      </div>
      {schuetz_page3}
    </div>
  </div>
  {footer_html()}
</section>

<!-- PAGE 4: ABOUT THE PROGRAMME (HEINRICH SCHÜTZ II) -->
<section class="page">
  {header_html(4)}
  <div class="page-body about-body">
    <div class="about-prose">
      {schuetz_page4_top}
      <blockquote class="schuetz-quote">{d["schuetz_quote"]}</blockquote>
      {schuetz_p3}
    </div>
  </div>
  {footer_html()}
</section>

<!-- PAGE 5: ABOUT THE PROGRAMME (HABSBURG + BRASS I) -->
<section class="page">
  {header_html(5)}
  <div class="page-body about-body">
    <div class="about-prose relaxed">
      <h3 class="sub-heading first">{d["habsburg_heading"]}</h3>
      {habsburg_paras}
      <h3 class="sub-heading">{d["brass_heading"]}</h3>
      {brass_page5}
    </div>
  </div>
  {footer_html()}
</section>

<!-- PAGE 6: ABOUT THE PROGRAMME (BRASS II + AUTHOR) -->
<section class="page">
  {header_html(6)}
  <div class="page-body about-body">
    <div class="about-prose relaxed">
      {brass_page6}
      <div class="about-author">— {d["about_author"]}</div>
    </div>
  </div>
  {footer_html()}
</section>

<!-- PAGE 7: BIOGRAPHIES & CONTACT -->
<section class="page">
  {header_html(7)}
  <div class="page-body bio-body">
    <div>
      <div><h2 class="bio-section-title">{d["bio_heading"]}</h2></div>

      <div class="bio-card">
        <div class="bio-card-head">
          <span class="bio-name">{d["bio_bteb_title"]}</span>
        </div>
        <div class="bio-text">{d["bio_bteb"]}</div>
      </div>

      <div class="bio-card">
        <div class="bio-card-head">
          <span class="bio-name">{d["bio_plietzsch_title"]}</span>
          <span class="bio-role">{d["bio_plietzsch_role"]}</span>
        </div>
        <div class="bio-text">{d["bio_plietzsch"]}</div>
      </div>

      <div class="bio-card">
        <div class="bio-card-head">
          <span class="bio-name">Pedro Alcàcer Doria</span>
          <span class="bio-role">{d["bio_pedro_role"]}</span>
        </div>
        <div class="bio-text">{d["bio_pedro"]}</div>
      </div>
    </div>

    <div class="contact-block">
      <span class="contact-name">BAROCKTROMPETEN ENSEMBLE BERLIN &amp; PEDRO ALCÀCER DORIA</span><br>
      {d["contact_city"]}<br>
      www.bteb.de &nbsp;|&nbsp; www.pedroalcacer.com &nbsp;|&nbsp; E-mail: palcacer@gmail.com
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

    parts = [
        f'*{d["cover_composers"]}*',
        *d["about_intro"],
        f'### {d["schuetz_heading"]}',
        *d["schuetz_part1"],
        *d["schuetz_part2"],
        f'> {d["schuetz_quote"]}',
        *d["schuetz_part3"],
        f'### {d["habsburg_heading"]}',
        *d["habsburg_paras"],
        f'### {d["brass_heading"]}',
        *d["brass_paras"],
        f'*{d["about_author"]}*',
        f'[{d["youtube_cta_label"]}]({YT_PLAYLIST_URL}) · [{d["bteb_link_label"]}]({BTEB_SOURCE_URL})',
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
    ensemble_b64 = img_b64("bteb-ensemble.jpg")
    schuetz_b64 = img_b64("schuetz-portrait.jpg")

    async with async_playwright() as p:
        try:
            browser = await p.chromium.launch(headless=True, channel="chrome")
        except Exception:
            browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()

        for lang in LANGUAGES:
            html = build_html(lang, ensemble_b64, schuetz_b64)
            html_path = OUT / f"{SLUG}_{lang}.html"
            html_path.write_text(html, encoding="utf-8")

            pdf_path = STATIC_PDF_DIR / f"{SLUG}_{lang}.pdf"
            await page.goto(f"file://{html_path.resolve()}", wait_until="networkidle")
            await page.evaluate("() => document.fonts.ready")
            await page.wait_for_timeout(150)

            # Overflow self-check across all 6 A4 sections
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
                print(f"OK [{lang}] zero overflow across all 7 pages")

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
