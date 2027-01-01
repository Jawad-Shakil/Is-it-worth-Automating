# Manual test cases

Status: Pass, Fail or Not run. Add the date, browser and device when you run them.

## Access and first view

| Test ID | Test case | Expected outcome | Pre-requisites | Status |
|---|---|---|---|---|
| MT-01 | Validate if the website is accessible | Website should open up | Valid internet connection and web browser | Not run |
| MT-02 | Validate the first view | Required fields are blank and the page asks for two inputs | Website open in a browser | Not run |
| MT-03 | Validate "Try an example" | Result, timeline and four charts appear | Website open in a browser | Not run |
| MT-04 | Validate "Reset" | Required fields go blank and other fields return to their starting values | Sample loaded with "Try an example" | Not run |

## Calculation

| Test ID | Test case | Expected outcome | Pre-requisites | Status |
|---|---|---|---|---|
| MT-05 | Validate the sample result | 733.3 hours saved, 413.3 hours ahead, time return 129%, cash return -100% | Sample loaded with "Try an example" | Not run |
| MT-06 | Enter 900 in "Payments you will stop" | Cash return is 200% and cash breaks even at 2 months | Sample loaded with "Try an example" | Not run |
| MT-07 | Set "Months left in the project" to 6 | 26.7 hours behind and "Not worth it" | Sample loaded with "Try an example" | Not run |
| MT-08 | Enter 1 hour 30 minutes for time by hand | Hours chart shows 300 manual hours a month | Sample loaded with "Try an example" | Not run |
| MT-09 | Set checking time to 40 minutes | A warning appears and automation takes more hours than manual work | Sample loaded with "Try an example" | Not run |

## Input handling

| Test ID | Test case | Expected outcome | Pre-requisites | Status |
|---|---|---|---|---|
| MT-10 | Clear "How much of the task can be automated" | Page asks for the required input | Sample loaded with "Try an example" | Not run |
| MT-11 | Enter 121 in months left | Error "Enter 1 to 120" and charts are hidden | Sample loaded with "Try an example" | Not run |
| MT-12 | Enter -1 in times the task is done | An error appears under the field | Sample loaded with "Try an example" | Not run |
| MT-13 | Enter 41 hours for time by hand | A warning appears and the result still calculates | Sample loaded with "Try an example" | Not run |
| MT-14 | Type letters and symbols into number fields | No broken values; invalid or empty input is reported | Sample loaded with "Try an example" | Not run |
| MT-26 | Enter 1.5 in each number field | "Enter a whole number" appears and charts are hidden | Sample loaded with "Try an example" | Not run |
| MT-15 | Change effort to 320 hours, then 40 days | Both give the same result as 2 person-months | Sample loaded with "Try an example" | Not run |

## Charts and export

| Test ID | Test case | Expected outcome | Pre-requisites | Status |
|---|---|---|---|---|
| MT-16 | Click each bar, slice and month | An explanation opens with figures that match the chart | Sample loaded with "Try an example" | Not run |
| MT-17 | Change an input while an explanation is open | The explanation updates | Sample loaded with "Try an example", one explanation open | Not run |
| MT-18 | Choose a month from the list | Cash and time position for that month appear | Sample loaded with "Try an example" | Not run |
| MT-19 | Validate "Export CSV" | File downloads and matches the screen | Sample loaded with "Try an example" | Not run |
| MT-20 | Validate "Save as PDF" | Print preview is readable, with no cut-off content | Sample loaded with "Try an example" | Not run |

## Usability and compatibility

| Test ID | Test case | Expected outcome | Pre-requisites | Status |
|---|---|---|---|---|
| MT-21 | Use the page with the keyboard only | Every control is reachable and the focused one is visible | Sample loaded with "Try an example" | Not run |
| MT-22 | Zoom the browser to 200% | Content stays readable with no overlap | Sample loaded with "Try an example" | Not run |
| MT-23 | Open on a phone | No sideways scroll and all labels are readable | Phone with internet connection | Not run |
| MT-24 | Open in Chrome, Edge and Firefox | Layout and results are the same | All three browsers installed | Not run |
| MT-25 | Ask a new user whether to automate the sample task | They answer and explain why without help | Sample loaded with "Try an example", a person who has not seen the tool | Not run |
