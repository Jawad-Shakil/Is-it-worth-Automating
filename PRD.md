# PRD: Is It Worth Automating?

Jawad Shakil - Final, 27 December 2026

## Problem
Teams often say “automation saves us hours” and people hear “it saves us money”. These are not the same. We think this is a common mix-up, and we still need to check that with real users.

## Who it is for
A team lead asking, “Will automating this task pay off before the project ends?”

## What the first version does
- Dark, full-width dashboard: inputs on the left, results on the right, stacked on phones
- Dropdowns for hours, days or months
- Opens with a made-up example
- INR or USD, reset, CSV download and save as PDF
- A “How this is calculated” panel
- Runs in the browser, with no sign-in, server or AI

Saving work, comparing many tasks and reuse on other projects can come later.

## What you type in
| Question | Example value |
|---|---|
| Project length in months | 12 |
| Times the task is done each month | 200 |
| Minutes by hand | 30 |
| Minutes to check each automated result | 5 |
| Time to develop, total (hours, days, person-months) | 2 person-months |
| People developing it | 1 |
| Cost of one person (per hour or month) | 3,200 per month |
| Upkeep each month (hours, days, fixed cost) | 10 hours |
| Monthly running costs | 300 |
| Extra one-time spending | 0 |
| Payments you will stop each month | 0 |

A day is 8 hours. A person-month is 20 working days (editable). The user enters the exchange rate.

## What you get back
| Answer | Example, 12 months |
|---|---|
| Months to build / months of use | 2 / 10 |
| Build cost | 6,400 |
| Net hours saved each month | about 73 |
| Net monthly benefit | about 1,167 |
| Time value by project end | about 5,267 ahead |
| Pays off | month 8 |
| Real money by project end | 3,000 lost |
| Return on investment (ROI) | 46% |

ROI = (value of hours saved − total cost) ÷ total cost, over the project. Total cost covers building, upkeep and running.

A 6-month project ends about 1,733 behind (ROI −21%) and needs 52 more runs a month to break even. If 25% less time is saved, the 12-month result drops to about 1,600 ahead.

## Charts
- Cost against savings at 12, 24 and 36 months
- Hours each month
- Build, upkeep and running costs
- Return over 36 months, assuming the task continues

## It is ready when
- Example numbers give the example answers
- Hours, days and person-months agree for the same work
- Time saved and money saved are shown separately
- It says when it won’t pay off in time
- Missing or negative numbers show a helpful message
- It works on phone and computer
- Charts update, and CSV and PDF downloads work

## How we know it works
Three people try it. Each can explain, without help, what the ROI means and why time saved is not money saved.

## Things to watch out for
- Answers are estimates, only as good as the inputs
- Setup delays, automation failures and quality benefits are not counted
- Use no Ubisoft data, code or internal names
