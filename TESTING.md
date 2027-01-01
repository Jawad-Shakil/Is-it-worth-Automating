# How I tried to break it

Automated browser tests for the calculator, written with AI help. Latest run: **51 passed, 0 failed** (2 January 2027, Chromium).

"The sample" means the values filled in by **Try an example**. Tests T02 to T08 change only what is listed.

| ID | Scenario | What the test does | What should happen |
|---|---|---|---|
| T01 | First visit | Opens the page | It asks for the two required inputs instead of guessing |
| T02 | Sample task | Loads the example | $3,067 more than by hand, 733.3 hours saved, time return 129% |
| T02b | Higher rate | Current person costs $20 an hour | $5,267 saved |
| T03 | Tools stop | Stops $900 a month | $5,933 saved |
| T04 | Short project | 6 months left | $5,067 more, 26.7 hours behind |
| T05 | Task ends early | 50% automatable, 4 months | 273.3 hours behind |
| T06 | Build too long | 30 person-months | Not worth automating |
| T07 | Slow checking | 40 minutes to check | Takes more hours than by hand |
| T08 | Hours and minutes | 1 hour 30 minutes | 300 manual hours |
| T09 | Limits (13 fields) | Lowest, highest, too high, negative, blank | Valid values calculate; others show an error and hide the charts |
| T10 | Unusual values | Very long project, task or run count | A warning, and it still calculates |
| T11 | Units | Same effort in person-months, hours and days | Identical result |
| T12 | Random inputs | 100 mixed cases checked against a separate calculation | Hours saved, time return and money saved agree |
| T13 | Reset | Loads the sample, then resets | Required fields are blank again |
| T14 | Chart clicks | Clicks every bar, slice and month | Each shows an explanation |
| T15 | Keyboard | Presses Enter on a chart bar | The explanation opens |
| T16 | Long and short projects | 6, 12 and 120 months | Month charts end 3 months after the work ends |
| T17 | CSV export | Downloads when cost is never recovered | Says "never", with no broken values |
| T18 | Removed features | Looks for currency and optional fields | None are there |
| T19 | Screen sizes | 1366, 768 and 375 px wide | No sideways scroll or cut-off chart text; break-even marker on the colour change |
| T20 | Decimals (17 inputs) | Types 1.5 into each | "Enter a whole number" and the charts are hidden |

Every test that opens the page also fails on a script error, or on "NaN", "undefined" or "Infinity" on screen.

## What testing found, and what changed
| Found | Change |
|---|---|
| CSV showed "Infinity" when cash was never recovered | Writes "never" |
| "M36" and "Project ends" labels were cut off | Moved inside the chart |
| Subtitle still promised a ready-made example | Reworded |
| Month charts stayed flat long after the project ended | Charts now end 3 months after |
| 12, 24 and 36 month bars were identical | Replaced with one "by the end" pair |

## Run the tests yourself
You need Python 3.9 or later. From the repository folder:

```
python -m pip install -r tests/requirements.txt
python -m playwright install chromium
python -m pytest tests -v
```

## Not covered
Saved PDF contents, Firefox and Safari, a real phone, screen readers and the web font (blocked during tests). These tests check the maths against the stated formulas, not whether the formulas suit your team.
