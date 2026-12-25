# Clara website

Guide, support, accessibility and privacy pages for Clara, a high contrast keyboard for iPhone and iPad.
Plain HTML and CSS: no JavaScript, cookies or external resources.

- `docs/`: the published pages. Generated, do not edit by hand.
- `src/content.py` and `src/guide.py`: the texts, in five languages.
- `src/style.css`: the look.

After a change, run `python3 src/build.py`. To preview, run `python3 src/serve.py` and open http://127.0.0.1:8765/it/guide

When a key or a setting changes in the app, update the guide in all five languages.
