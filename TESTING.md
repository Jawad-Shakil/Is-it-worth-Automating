# How I tried to break it

Automated browser tests for the calculator, written with AI help. Latest run: **48 passed, 0 failed** (1 January 2027, Chromium).

"The sample" means the values filled in by **Try an example**. Tests T02 to T08 change only what is listed.

| ID | Scenario | What the test does | What should happen |
|---|---|---|---|
| T01 | First visit | Opens the page | It asks for the two required inputs instead of guessing |
| T02 | Sample task | Loads the sample | 733.3 hours saved, 413.3 hours ahead, time return 129%, cash return -100% |
| T03 | Payments stop | Stops $900 a month | Cash return 200%, cash breaks even at 2 months |
| T04 | Short project | 6 months left | 26.7 hours behind, time return -8%, not worth it |
| T05 | Task ends early | 50% automatable, needed for 4 months | 273.3 hours behind, time return -85% |
| T06 | Build too long | 30 person-months to build | No time saved, not worth it |
| T07 | Slow checking | Checking takes 40 minutes, by hand 30 | Automation takes more hours than manual work |
| T08 | Hours and minutes | 1 hour 30 minutes by hand | 300 manual hours a month |
| T09 | Limits (12 fields) | Lowest, highest, too high, negative, blank | Valid values calculate; others show an error and hide the charts |
| T10 | Unusual values | Very long project, task or run count | A warning, and it still calculates |
| T11 | Units | Same effort in person-months, hours and days | Identical result |
| T12 | Random inputs | 100 mixed cases checked against a separate calculation | Hours saved, time return and cash return agree |
| T13 | Reset | Loads the sample, then resets | Required fields are blank again |
| T14 | Chart clicks | Clicks every bar, slice and month | Each shows an explanation |
| T15 | Keyboard | Presses Enter on a chart bar | The explanation opens |
| T16 | Long and short projects | 6, 12 and 120 months | Month charts end 3 months after the work ends |
| T17 | CSV export | Downloads when cash is never recovered | Says "never", with no broken values |
| T18 | Removed features | Looks for currency and optional fields | None are there |
| T19 | Screen sizes | 1366, 768 and 375 px wide | No sideways scroll or cut-off chart text; break-even marker on the colour change |
| T20 | Decimals (16 inputs) | Types 1.5 into each | "Enter a whole number" and the charts are hidden |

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
