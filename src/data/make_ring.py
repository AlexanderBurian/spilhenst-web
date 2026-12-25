"""Saves a still picture of the plasmid ring for browsers that do not run scripts. Run after a build when the drawing changes."""
import io
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright
R = Path(__file__).parents[2]
with sync_playwright() as p:
    b = p.chromium.launch(); g = b.new_context(viewport={"width": 1600, "height": 900}, device_scale_factor=1.5, reduced_motion="reduce").new_page()
    g.goto((R / "site/index.html").as_uri()); c = g.locator("canvas.ring"); c.scroll_into_view_if_needed(); g.wait_for_timeout(500)
    im = Image.open(io.BytesIO(c.screenshot())).convert("RGB"); b.close()
f = R / "src/assets/img/ring-puc19.avif"; im.save(f, quality=60, speed=5); print(im.size, f.stat().st_size, "bytes")
