"""What stands on the screens in the hardware shots: one large gene process, and the thinnest possible frame of the application around it.

    python render/ui.py guide <folder of graded frames> <folder for the screens>

Nothing here is a measurement. The only sequence shown is a stretch of the public record of pUC19 (L09137.2), read from src/data.
"""
import base64, io, json, os, sys
from pathlib import Path

from PIL import Image

ROOT = Path(os.environ.get("ROOTDIR") or Path(__file__).resolve().parent.parent)
SEQ = json.loads((ROOT / "src/data/reference.json").read_text(encoding="utf-8"))["puc19"]["seq"]
COMP = str.maketrans("ACGT", "TGCA")

CSS = """
@font-face{font-family:"Inter Tight";src:url(INTER);font-weight:100 900}
@font-face{font-family:"Geist Mono";src:url(MONO);font-weight:100 900}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1280px;height:800px;overflow:hidden;color:#f2f0eb;font:450 12px/1 "Inter Tight",sans-serif;-webkit-font-smoothing:antialiased}
.view{position:absolute;inset:0}
.view:after{content:"";position:absolute;inset:0;background:linear-gradient(90deg,rgba(4,5,5,.80) 0,rgba(4,5,5,.30) 17%,transparent 30%),linear-gradient(0deg,rgba(4,5,5,.82) 0,transparent 19%),linear-gradient(180deg,rgba(4,5,5,.78) 0,rgba(4,5,5,.34) 14%,transparent 34%)}
.top{position:absolute;left:0;right:0;top:0;height:46px;display:flex;align-items:center;padding:0 20px;gap:26px;border-bottom:1px solid rgba(242,240,235,.13)}
.top b{font-weight:650;letter-spacing:.30em;font-size:11px;margin-right:14px}
.top span{color:rgba(242,240,235,.55)}.top .on{color:#f2f0eb;box-shadow:0 17px 0 -1px transparent;position:relative}
.top .on:after{content:"";position:absolute;left:0;right:0;bottom:-18px;height:2px;background:#dcae4e}
.rail{position:absolute;left:0;top:46px;bottom:86px;width:176px;padding:20px;display:grid;align-content:start;gap:15px;border-right:1px solid rgba(242,240,235,.13);background:rgba(4,5,5,.34)}
.rail p{display:flex;align-items:center;gap:10px;color:rgba(242,240,235,.80)}
.rail p:before{content:"";width:8px;height:8px;border:1px solid currentColor}
.rail p.on{color:#fff}.rail p.on:before{background:#dcae4e;border-color:#dcae4e}
.rail p.off{color:rgba(242,240,235,.38)}
.strip{position:absolute;left:0;right:0;bottom:0;height:86px;border-top:1px solid rgba(242,240,235,.13);background:rgba(4,5,5,.46);font:400 13px/1 "Geist Mono",monospace;letter-spacing:.246em;white-space:pre;overflow:hidden}
.strip div{position:absolute;left:20px}
.strip .a{top:33px;color:rgba(242,240,235,.92)}.strip .b{top:56px;color:rgba(242,240,235,.42)}
.strip i{font-style:normal;color:#040505;background:#dcae4e;box-shadow:0 0 0 3px #dcae4e;letter-spacing:.246em}
.strip .b i{color:#dcae4e;background:none;box-shadow:none}
.strip u{position:absolute;top:0;width:1px;height:9px;background:rgba(242,240,235,.35)}
.strip em{position:absolute;top:13px;font:400 9px/1 "Geist Mono",monospace;font-style:normal;letter-spacing:0;color:rgba(242,240,235,.45)}
svg{position:absolute;inset:0}
.aim{fill:none;stroke:#dcae4e;stroke-width:1.5}
"""
for word, file in (("INTER", "InterTight"), ("MONO", "GeistMono")):
    CSS = CSS.replace(f"url({word})", "url(data:font/woff2;base64," + base64.b64encode((ROOT / f"src/assets/fonts/{file}-latin.woff2").read_bytes()).decode() + ")")

STEP = 10.99  # one letter of the strip, in pixels


def strip(first, mark, length):
    """Both strands of pUC19 from one base on, with one recognition site marked."""
    top = SEQ[first - 1:first + 119]
    low = top.translate(COMP)
    k = mark - first
    row = lambda s: f"{s[:k]}<i>{s[k:k + length]}</i>{s[k + length:]}"
    marks = "".join(f'<u style="left:{20 + (b - first) * STEP:.1f}px"></u><em style="left:{26 + (b - first) * STEP:.1f}px">{b}</em>'
                    for b in range(first - first % 10 + 10, first + 114, 10))
    return f'<div class="strip">{marks}<div class="a">{row(top)}</div><div class="b">{row(low)}</div></div>'


def aim(x, y, w, h, c=16):
    """Four corners around the place where it happens."""
    return (f'<path class="aim" d="M{x} {y + c}V{y}H{x + c}M{x + w - c} {y}H{x + w}V{y + c}M{x + w} {y + h - c}V{y + h}H{x + w - c}M{x + c} {y + h}H{x}V{y + h - c}"/>')


VIEWS = {  # picture, open tab, layers (1 selected, 0 shown, -1 hidden), marks over the picture, strip
    "tree": ("Transcription", (("Gene", 0), ("RNA polymerase", 0), ("RNA", 1), ("Water", 0), ("Ribosomes", -1)), aim(716, 288, 176, 208), (2461, 2484, 3)),
    "guide": ("Editing", (("DNA", 0), ("Guide RNA", 1), ("Cas9", 0), ("Water", 0), ("Repair", -1)), aim(372, 226, 592, 336), (380, 396, 20)),
    "insert": ("Cloning", (("Vector", 0), ("Insert", 1), ("Ligase", 0), ("Water", 0), ("Primers", -1)), aim(372, 186, 520, 252), (380, 396, 6)),
}
TABS = ("Map", "Sequence", "Transcription", "Editing", "Cloning")

def page(name):
    """The frame of the application on its own, see-through where the process goes."""
    tab, layers, marks, (first, mark, length) = VIEWS[name]
    tabs = "".join(f'<span class="{"on" if t == tab else ""}">{t}</span>' for t in TABS)
    rail = "".join(f'<p class="{("", "on", "off")[v]}">{n}</p>' for n, v in layers)
    return (f'<!doctype html><meta charset="utf-8"><style>{CSS}</style><div class="view"></div><svg viewBox="0 0 1280 800">{marks}</svg>'
            f'<div class="top"><b>SPILHENST</b>{tabs}</div><div class="rail">{rail}</div>{strip(first, mark, length)}')


def frames(name, size=(1920, 1200)):
    """The same frame drawn once, at the size of the screen."""
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        p = b.new_context(viewport={"width": 1280, "height": 800}, device_scale_factor=size[0] / 1280).new_page()
        p.set_content(page(name)); p.evaluate("document.fonts.ready"); p.wait_for_timeout(300)
        shot = p.screenshot(omit_background=True); b.close()
    return Image.open(io.BytesIO(shot)).convert("RGBA")


if __name__ == "__main__":
    # python render/ui.py <view> <folder of graded frames, or one picture> <folder for the screens>
    name, src, out = sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3])
    over = frames(name); out.mkdir(parents=True, exist_ok=True)
    for f in sorted(src.glob("*.png")) if src.is_dir() else [src]:
        o = out / f"{f.stem}.jpg"
        if o.exists():
            continue
        im = Image.open(f).convert("RGB"); w, h = im.size; k = round(h * 1.6)
        im = im.crop(((w - k) // 2, 0, (w - k) // 2 + k, h)).resize(over.size, Image.LANCZOS).convert("RGBA")
        Image.alpha_composite(im, over).convert("RGB").save(o, quality=95, subsampling=0)
    print(name, len(list(out.glob("*.jpg"))))
