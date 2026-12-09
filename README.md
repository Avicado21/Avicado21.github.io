# avicado21.github.io

Plain static site: no build step needed to deploy. `build.py` regenerates the HTML if you'd rather edit content in one place.

## Deploy
1. Create a public repo named **Avicado21.github.io**.
2. Push everything in this folder to `main`.
3. Settings → Pages → Source: "Deploy from a branch", branch `main`, folder `/ (root)`.
4. Live at https://avicado21.github.io within a minute or two.

## Edit content
- Quick fix: edit the `.html` files directly.
- Bigger changes: edit the lists at the top of `build.py`, then run `python3 build.py`
  (this also rebuilds the search index and overwrites the HTML).
- Colors: the variables at the top of `assets/css/style.css`.

## Images to add
| File | What |
|---|---|
| `assets/img/headshot.jpg` | Done: cropped from the video thumbnail. Replace with any square photo. |
| `assets/img/projects/<slug>.png` | One per project, 1180x640 (295x160 at 4x). Then change `.svg` to `.png` in `build.py` (`thumb` and `detail-thumb` src) and rebuild. |
| `assets/Kottakota_Resume.pdf` | Resume linked from the header and home page. |

## Gallery
Photos live in `assets/img/gallery/`. Add one by dropping in a JPG (about 1600px on the long side) and adding an entry to `GALLERY` in `build.py`, then rebuild.

## Still TODO
- LivingSpaces: what it does, and the month/year.
- SOAR simulator: language and libraries (the "Built with" line).
- Home page: a personal line in the third paragraph (search build.py for TODO).
- Link pills for any public artifacts (pptxtractionXL report/slides, demos, videos).
