# Is it worth automating?

A simple calculator that compares doing a task by hand with automating it. It works for any kind of repeat task.

**Try it:** https://jawad-shakil.github.io/Is-it-worth-Automating/

## What it shows
- Cost by hand and cost when automated
- When the cost is recovered
- Hours saved, and return on cost and on time
- Charts you can click to see the maths

## How to use it
Open `index.html` in a web browser, fill in the form, or click **Try an example**. The result is an estimate. A saving is real money only if you would otherwise have spent it.

## How I built it
I started with a problem I have faced: deciding if a task is worth automating in the time available. I wrote a PRD, built a first version, tried it, and changed it in small steps. I used AI tools to write code and tests. The problem and the product choices are mine.

## Tech stack
| Part | What is used |
|---|---|
| Page | HTML, CSS and plain JavaScript in one file |
| Charts | SVG drawn by the page's own code |
| Font | IBM Plex Sans from Google Fonts |
| Hosting | GitHub Pages |
| Automated tests | Python, pytest and Playwright (Chromium) |
| Test runs on GitHub | GitHub Actions |
| Server or database | None. Your inputs stay in the browser |

## Testing
- **Automated:** 51 tests passed in Chromium on 2 January 2027. See [TESTING.md](TESTING.md).
- **Manual:** 62 test cases, with their status, in [MANUAL_TESTS.md](MANUAL_TESTS.md).

Run the automated tests from this folder:

```
python -m pip install -r tests/requirements.txt
python -m playwright install chromium
python -m pytest tests -v
```
