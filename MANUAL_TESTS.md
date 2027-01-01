# Manual test cases

Status: Pass, Fail or Not run. "Example loaded" means "Try an example" was clicked.

Date run:    
Browser and device:    

## Access and first view

| Test ID | Test case | Expected outcome | Pre-requisites | Status |
|---|---|---|---|---|
| MT-01 | Validate if the website is accessible | Website should open up | Valid internet connection and web browser | Not run |
| MT-02 | Validate the page loads after a refresh | Page opens again with no errors | Website open | Not run |
| MT-03 | Validate the first view | Three required fields are blank and the page asks for them | Website open | Not run |
| MT-04 | Validate the page title and heading | Both say "Is it worth automating?" | Website open | Not run |
| MT-05 | Validate "Try an example" | Result, timeline and four charts appear | Website open | Not run |
| MT-06 | Validate "Reset" | Required fields go blank | Example loaded | Not run |
| MT-07 | Validate sections open and close | "The task", "Building it" and "Running it" open and close | Website open | Not run |

## Required fields

| Test ID | Test case | Expected outcome | Pre-requisites | Status |
|---|---|---|---|---|
| MT-08 | Validate: Leave the current person's cost blank | Page asks for it | Example loaded | Not run |
| MT-09 | Validate: Leave automation percentage blank | Page asks for it | Example loaded | Not run |
| MT-10 | Validate: Leave months needed blank | Page asks for it | Example loaded | Not run |
| MT-11 | Validate: Clear months left in the project | An error appears and charts are hidden | Example loaded | Not run |

## Input limits

| Test ID | Test case | Expected outcome | Pre-requisites | Status |
|---|---|---|---|---|
| MT-12 | Validate: Enter 0 months left | Error "Enter 1 to 120" | Example loaded | Not run |
| MT-13 | Validate: Enter 120 months left | Accepted, with a warning | Example loaded | Not run |
| MT-14 | Validate: Enter 121 months left | Error "Enter 1 to 120" | Example loaded | Not run |
| MT-15 | Validate: Enter 101 as automation percentage | An error appears | Example loaded | Not run |
| MT-16 | Validate: Enter -1 as times per month | An error appears | Example loaded | Not run |
| MT-17 | Validate: Enter 0 people building | An error appears | Example loaded | Not run |
| MT-18 | Validate: Enter 32 working days | An error appears | Example loaded | Not run |
| MT-19 | Validate: Enter 10001 times per month | A warning appears and the result still shows | Example loaded | Not run |
| MT-20 | Validate: Enter 41 hours for time by hand | A warning appears | Example loaded | Not run |

## Input types

| Test ID | Test case | Expected outcome | Pre-requisites | Status |
|---|---|---|---|---|
| MT-21 | Validate: Enter 1.5 in each number field | "Enter a whole number" appears | Example loaded | Not run |
| MT-22 | Validate: Type letters into number fields | Letters are not accepted or an error appears | Example loaded | Not run |
| MT-23 | Validate: Type symbols such as $ and % | No broken values appear | Example loaded | Not run |
| MT-24 | Validate: Paste text into a number field | No broken values appear | Example loaded | Not run |
| MT-25 | Validate: Enter a very long number | An error appears; layout stays intact | Example loaded | Not run |

## Units

| Test ID | Test case | Expected outcome | Pre-requisites | Status |
|---|---|---|---|---|
| MT-26 | Validate: Enter effort as 320 hours | Same result as 2 person-months | Example loaded | Not run |
| MT-27 | Validate: Enter effort as 40 days | Same result as 2 person-months | Example loaded | Not run |
| MT-28 | Validate: Enter builder cost as 20 per hour | Same result as 3200 per month | Example loaded | Not run |
| MT-29 | Validate: Enter current person cost as 1600 per month | Same result as 10 per hour | Example loaded | Not run |
| MT-30 | Validate: Change upkeep between hours, days and fixed cost | Result updates correctly | Example loaded | Not run |
| MT-31 | Validate: Enter 1 hour 30 minutes by hand | Hours chart shows 300 manual hours | Example loaded | Not run |

## Calculation

| Test ID | Test case | Expected outcome | Pre-requisites | Status |
|---|---|---|---|---|
| MT-32 | Validate: Check the example result | $3,067 more than by hand; 733.3 hours saved; time return 129% | Example loaded | Not run |
| MT-33 | Validate: Enter 20 per hour for the current person | Cost reduced or avoided: $5,267 | Example loaded | Not run |
| MT-34 | Validate: Enter 900 in payments you will stop | Cost reduced or avoided: $5,933 | Example loaded | Not run |
| MT-35 | Validate: Set months left to 6 | $5,067 more; 26.7 hours behind | Example loaded | Not run |
| MT-36 | Validate: Set automation 50% and months needed 4 | 273.3 hours behind | Example loaded | Not run |
| MT-37 | Validate: Set build effort to 30 person-months | "Not worth automating" | Example loaded | Not run |
| MT-38 | Validate: Set checking time above manual time | Warning and no saving | Example loaded | Not run |
| MT-39 | Validate: Set months needed below months left | Timeline says "Task ends" | Example loaded | Not run |

## Timeline and charts

| Test ID | Test case | Expected outcome | Pre-requisites | Status |
|---|---|---|---|---|
| MT-40 | Validate: Check the break-even marker with 20 per hour | Marker sits where amber turns green | Example loaded | Not run |
| MT-41 | Validate: Click "Done by hand" and "Automated" | Each explains its total | Example loaded | Not run |
| MT-42 | Validate: Click each hours bar | Explanation matches the bar | Example loaded | Not run |
| MT-43 | Validate: Click each money slice | Amount and share are explained | Example loaded | Not run |
| MT-44 | Validate: Click months on the line charts | Money and time for that month appear | Example loaded | Not run |
| MT-45 | Validate: Choose a month from the list | Same explanation appears | Example loaded | Not run |
| MT-46 | Validate: Change an input with an explanation open | Explanation updates | Explanation open | Not run |
| MT-47 | Validate: Open "All figures" and "How this is calculated" | Text opens and matches the page | Example loaded | Not run |

## Export

| Test ID | Test case | Expected outcome | Pre-requisites | Status |
|---|---|---|---|---|
| MT-48 | Validate: Click "Export CSV" | File downloads | Example loaded | Not run |
| MT-49 | Validate: Compare CSV with the screen | Values match | CSV downloaded | Not run |
| MT-50 | Validate: Export when cost is never recovered | File says "never" | Current person cost set to 1 | Not run |
| MT-51 | Validate: Click "Save as PDF" | Print preview is readable and nothing is cut off | Example loaded | Not run |

## Usability and devices

| Test ID | Test case | Expected outcome | Pre-requisites | Status |
|---|---|---|---|---|
| MT-52 | Validate: Use only the keyboard | All controls can be reached and focus is visible | Example loaded | Not run |
| MT-53 | Validate: Zoom to 200% | No overlap or cut-off text | Example loaded | Not run |
| MT-54 | Validate: Open on a phone | No sideways scroll | Phone with internet | Not run |
| MT-55 | Validate: Rotate the phone | Layout adjusts | Phone with page open | Not run |
| MT-56 | Validate: Open in Chrome | Works the same | Chrome installed | Not run |
| MT-57 | Validate: Open in Edge | Works the same | Edge installed | Not run |
| MT-58 | Validate: Open in Firefox | Works the same | Firefox installed | Not run |
| MT-59 | Validate: Open in Safari | Works the same | Mac or iPhone | Not run |
| MT-60 | Validate: Use a screen reader on the inputs | Each field name is read out | Screen reader on | Not run |
| MT-61 | Validate: Ask a new user if the example is worth automating | They answer and explain why without help | A person new to the tool | Not run |
| MT-62 | Validate: Read every label and message | Words are simple and clear | Website open | Not run |
