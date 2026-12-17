"""dc-field-kit derleyicisi: 50 saha kontrol listesini doğrular ve statik siteye çevirir.

Kapı mantığı: eksik başlık, boş madde, tekrarlı kimlik veya 50'den az doküman varsa
derleme başarısız olur (çıkış kodu 1). Böylece "yayında 50 doküman" iddiası denetlenebilir.
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = ROOT / "checklists"
OUT = ROOT / "docs"
HEADINGS = ["Amaç", "Ne zaman", "Sahip", "Girdiler", "Adımlar", "Kabul kanıtı", "Tuzaklar", "Kaynak"]
MIN_STEPS = 6
MIN_DOCS = 50


def parse(path: Path, errors: list[str]) -> dict | None:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    if not lines or not lines[0].startswith("# "):
        errors.append(f"{path.name}: ilk satır başlık değil")
        return None
    title = lines[0][2:].strip()
    sections: dict[str, list[str]] = {}
    current = None
    for line in lines[1:]:
        if line.startswith("## "):
            current = line[3:].strip()
            sections[current] = []
        elif current:
            sections[current].append(line)
    missing = [h for h in HEADINGS if h not in sections]
    if missing:
        errors.append(f"{path.name}: eksik bölüm(ler): {', '.join(missing)}")
        return None
    steps = [l for l in sections["Adımlar"] if re.match(r"^\d+\.\s+\S", l.strip())]
    if len(steps) < MIN_STEPS:
        errors.append(f"{path.name}: adım sayısı {len(steps)} < {MIN_STEPS}")
        return None
    doc_id = path.stem
    return {
        "id": doc_id,
        "title": title,
        "group": sections.get("Grup", ["Genel"])[0].strip() if "Grup" in sections else "Genel",
        "sections": {k: [x for x in v if x.strip()] for k, v in sections.items()},
        "steps": steps,
        "path": path,
    }


def inline(s: str) -> str:
    s = html.escape(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"`(.+?)`", r"<code>\1</code>", s)
    return s


def render_md(lines: list[str]) -> str:
    out: list[str] = []
    in_list = False
    for raw in lines:
        line = raw.rstrip()
        if not line:
            if in_list:
                out.append("</ul>")
                in_list = False
            continue
        if re.match(r"^\d+\.\s", line):
            if not in_list:
                out.append("<ul>")
                in_list = True
            out.append(f"<li>{inline(re.sub(r'^\\d+\\.\\s+', '', line))}</li>")
        elif line.startswith("- "):
            if not in_list:
                out.append("<ul>")
                in_list = True
            out.append(f"<li>{inline(line[2:])}</li>")
        else:
            if in_list:
                out.append("</ul>")
                in_list = False
            out.append(f"<p>{inline(line)}</p>")
    if in_list:
        out.append("</ul>")
    return "\n".join(out)


def page(doc: dict, body: str) -> str:
    return f"""<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(doc['title'])} — dc-field-kit</title>
<style>
:root{{color-scheme:light dark}}
body{{margin:0 auto;max-width:820px;padding:32px 22px 60px;font:16px/1.6 ui-sans-serif,-apple-system,"Segoe UI",Roboto,sans-serif;background:#fff;color:#1b2430}}
a{{color:#2f6fdb}} .kicker{{font-size:12px;letter-spacing:.8px;text-transform:uppercase;color:#5c6775}}
h1{{font-size:27px;letter-spacing:-.5px;margin:6px 0 4px}}
h2{{font-size:13px;text-transform:uppercase;letter-spacing:.8px;color:#5c6775;margin:26px 0 8px;border-bottom:1px solid #e2e6ec;padding-bottom:5px}}
code{{background:#f2f4f7;padding:1px 5px;border-radius:4px;font-size:.9em}}
li{{margin:3px 0}} footer{{margin-top:40px;color:#5c6775;font-size:12.5px}}
@media (prefers-color-scheme:dark){{body{{background:#0f1115;color:#e7e9ee}}h2{{border-color:#242a33}}code{{background:#1b2028}}}}
</style></head><body>
<p class="kicker">{html.escape(doc['group'])} · {doc['id']}</p>
<h1>{html.escape(doc['title'])}</h1>
{body}
<footer>dc-field-kit · şablon: projeye ve yerel mevzuata göre uyarlanır · <a href="index.html">tüm listeler</a></footer>
</body></html>"""


def build() -> int:
    errors: list[str] = []
    if not SRC.is_dir():
        print("checklists/ yok", file=sys.stderr)
        return 1
    docs = [d for d in (parse(p, errors) for p in sorted(SRC.glob("*.md"))) if d]
    ids = [d["id"] for d in docs]
    dupes = {i for i in ids if ids.count(i) > 1}
    if dupes:
        errors.append(f"tekrarlı kimlik: {', '.join(sorted(dupes))}")
    if len(docs) < MIN_DOCS:
        errors.append(f"doküman sayısı {len(docs)} < {MIN_DOCS}")
    if errors:
        print(f"DERLEME BAŞARISIZ ({len(errors)} hata):", file=sys.stderr)
        for e in errors:
            print(" -", e, file=sys.stderr)
        return 1

    OUT.mkdir(exist_ok=True)
    for d in docs:
        body = "\n".join(
            f"<h2>{html.escape(h)}</h2>\n{render_md(d['sections'][h])}"
            for h in HEADINGS
        )
        (OUT / f"{d['id']}.html").write_text(page(d, body), encoding="utf-8")

    groups: dict[str, list[dict]] = {}
    for d in docs:
        groups.setdefault(d["group"], []).append(d)
    cards = []
    for g in sorted(groups):
        items = "".join(
            f'<li><a href="{d["id"]}.html">{html.escape(d["title"])}</a> '
            f'<span class="n">{len(d["steps"])} adım</span></li>'
            for d in sorted(groups[g], key=lambda x: x["title"])
        )
        cards.append(f'<section><h2>{html.escape(g)} <span class="n">{len(groups[g])}</span></h2>'
                     f'<ul class="docs">{items}</ul></section>')
    total_steps = sum(len(d["steps"]) for d in docs)
    index = f"""<!DOCTYPE html><html lang="tr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>dc-field-kit — {len(docs)} saha kontrol listesi</title>
<style>
:root{{color-scheme:light dark}}
body{{margin:0 auto;max-width:900px;padding:34px 22px 60px;font:16px/1.6 ui-sans-serif,-apple-system,"Segoe UI",Roboto,sans-serif;background:#fff;color:#1b2430}}
h1{{font-size:30px;letter-spacing:-.6px;margin:0 0 6px}}
.sub{{color:#5c6775;margin:0 0 22px}}
.stats{{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:10px;margin-bottom:26px}}
.stats div{{border:1px solid #e2e6ec;border-radius:10px;padding:12px}}
.stats b{{display:block;font-size:24px;letter-spacing:-.5px}} .stats span{{font-size:11.5px;color:#5c6775}}
h2{{font-size:13px;text-transform:uppercase;letter-spacing:.9px;color:#5c6775;margin:26px 0 8px;border-bottom:1px solid #e2e6ec;padding-bottom:5px}}
ul.docs{{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:1fr 1fr;gap:2px 18px}}
ul.docs li{{padding:4px 0;border-bottom:1px dotted #e2e6ec}} a{{color:#2f6fdb;text-decoration:none}}
a:hover{{text-decoration:underline}} .n{{color:#5c6775;font-size:12.5px}}
footer{{margin-top:36px;color:#5c6775;font-size:12.5px}}
.hero{{border:1px solid #cfe0f7;background:linear-gradient(135deg,#f2f7ff,#eefbff);border-radius:14px;
padding:16px 18px;margin:0 0 22px;display:flex;gap:16px;align-items:center;justify-content:space-between;flex-wrap:wrap}}
.hero b{{display:block;font-size:16px;letter-spacing:-.2px}}
.hero span{{font-size:12.5px;color:#41506a}}
.hero a{{background:#1b6bd6;color:#fff;text-decoration:none;padding:10px 15px;border-radius:9px;font-weight:700;font-size:13.5px;white-space:nowrap}}
.map{{display:grid;grid-template-columns:repeat(5,1fr);gap:8px;margin:0 0 26px}}
.map div{{border:1px solid #e2e6ec;border-radius:10px;padding:9px 10px;position:relative;min-height:96px}}
.map div:not(:last-child)::after{{content:"→";position:absolute;right:-9px;top:50%;color:#9aa8bd;font-size:13px}}
.map h3{{margin:0 0 3px;font-size:12px;letter-spacing:.4px;text-transform:uppercase;color:#41506a}}
.map p{{margin:0 0 6px;font-size:11px;color:#5c6775}}
.map a{{display:block;font-size:11.5px;color:#2f6fdb;text-decoration:none;line-height:1.5}}
@media (max-width:760px){{.map{{grid-template-columns:1fr 1fr}}}}
@media (prefers-color-scheme:dark){{.hero{{border-color:#243044;background:linear-gradient(135deg,#111b2b,#0f1d22)}}.hero span{{color:#9fb0c9}}.map div{{border-color:#242a33}}.map h3{{color:#9fb0c9}}}}
@media (max-width:700px){{ul.docs{{grid-template-columns:1fr}}}}
@media (prefers-color-scheme:dark){{body{{background:#0f1115;color:#e7e9ee}}h2{{border-color:#242a33}}ul.docs li{{border-color:#242a33}}.stats div{{border-color:#242a33}}}}
</style></head><body>
<h1>dc-field-kit</h1>
<p class="sub">Kritik tesis ve veri merkezi operasyonları için saha kontrol listeleri.
Şablon niteliğindedir: projeye, tesis tipine ve yerel mevzuata göre uyarlanır.</p>
<div class="hero">
  <div><b>Tesisin 12 vardiyasını yönet: simülatör</b>
  <span>Chiller arızası, PUE sapması, refakatsiz tedarikçi, 24 saat bildirimi… Her karar bir kontrol listesine bağlanır.</span></div>
  <a href="sim.html">Simülasyonu başlat →</a>
</div>
<div class="map">
  <div><h3>1 · Planla</h3><p>kapsam, ITP</p>
    <a href="itp-plan.html">ITP hazırlama</a><a href="fat-factory-acceptance.html">FAT planı</a></div>
  <div><h3>2 · Devreye al</h3><p>test, kanıt</p>
    <a href="sat-site-acceptance.html">SAT kabulü</a><a href="loop-check.html">Loop check</a><a href="handover.html">Devir-teslim</a></div>
  <div><h3>3 · İşlet</h3><p>vardiya, MOP</p>
    <a href="mop.html">MOP yazımı</a><a href="shift-handover.html">Vardiya devri</a><a href="incident-log.html">Olay kaydı</a></div>
  <div><h3>4 · İyileştir</h3><p>enerji, denetim</p>
    <a href="pue-monthly-close.html">PUE kapanışı</a><a href="nis2-gap.html">NIS2 gap</a><a href="capacity-review.html">Kapasite</a></div>
  <div><h3>5 · Kapat</h3><p>arşiv, imha</p>
    <a href="decommission.html">Devreden çıkarma</a><a href="backup-restore.html">Geri dönüş testi</a></div>
</div>
<div class="stats">
  <div><b>{len(docs)}</b><span>kontrol listesi</span></div>
  <div><b>{total_steps}</b><span>toplam adım</span></div>
  <div><b>{len(groups)}</b><span>grup</span></div>
  <div><b>{len(docs)}</b><span>canlı sayfa</span></div>
</div>
{''.join(cards)}
<footer>Üreten: Hüseyin Karaoğlu · MIT lisansıyla yayımlanmıştır · her liste kendi kanıt alanını tanımlar</footer>
</body></html>"""
    sim = ROOT / "sim" / "index.html"
    if sim.exists():
        (OUT / "sim.html").write_text(sim.read_text(encoding="utf-8"), encoding="utf-8")
    # sitemap + 404 (alt sitede kendi 404'ü)
    base = "https://huseyin-karaoglu.github.io/dc-field-kit/"
    urls = [base] + [f"{base}{d['id']}.html" for d in docs] + [f"{base}sim.html"]
    (OUT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n", encoding="utf-8")
    (OUT / "404.html").write_text(
        page({"id": "404", "title": "Sayfa bulunamadı", "group": "dc-field-kit",
              "sections": {"Amaç": ["Aradığınız sayfa yok."], "Ne zaman": ["—"], "Sahip": ["—"],
                           "Girdiler": ["—"], "Adımlar": ["1. Ana sayfaya dönün"],
                           "Kabul kanıtı": ["—"], "Tuzaklar": ["—"], "Kaynak": ["—"]},
              "steps": ["1. Ana sayfaya dönün"], "path": Path("404")},
             '<p><a href="index.html">Tüm kontrol listelerine dön</a></p>'), encoding="utf-8")
    (OUT / "index.html").write_text(index, encoding="utf-8")
    print(f"OK: {len(docs)} doküman, {total_steps} adım, {len(groups)} grup → {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(build())
