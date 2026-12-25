# SPILHENST website

A static website: 115 pages, one stylesheet, one script, no framework.

| Folder | Contents |
|---|---|
| `src/content` | Text and structure of every page |
| `src/assets` | Stylesheet, script, fonts, logo and the opening films |
| `src/photos` | Original pictures and their credits |
| `src/data` | Public sequence records and the numbers calculated from them |
| `render` | Blender and Python scenes behind the films and drawings |

## Build

```
pip install pillow
python src/build.py
python src/check.py
python -m http.server 8127 --directory site
```

The finished website is written to `site`. The `gh-pages` branch holds the published copy.

`python src/logo.py` redraws the logo files. It needs Playwright.

## Rights

The name, logo, text, films and drawings belong to SPILHENST, except the microscope film (`scope`), which is by Edward Jenner on Pexels. Photographs belong to their authors, who are listed in `src/photos/credits.json`.
