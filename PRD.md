# PRD: Is It Worth Automating?

Jawad Shakil - Updated 27 December 2026

## Problem
I have faced this myself. Teams often need to decide whether a task is worth automating in the time available, or whether manual QC would do the job more cost-effectively. “Automation saves us hours” can also be heard as “it saves us money”. These are not the same.

## Who it is for
A team or team lead asking, “Will automating this task pay off before the project ends?”

## Goal
- Help teams decide faster whether to automate a task
- Show what to automate and what not to, especially when a solution only works for one project

**Projects that can reuse the solution:** as a simple workaround, extend the project length to include the later projects. This assumes the task runs at the same rate there. Add any cost of adapting the solution under extra one-time spending.

## Not in this version
- Saving history, comparing tasks, or portfolio and project management
- Modelling each reusing project separately
- Judging quality or coverage benefits

## What the first version does
- Dark, full-width dashboard: inputs on the left, results on the right, stacked on phones
- Dropdowns for hours, days or months
- Opens with a made-up example
- INR or USD, reset, CSV download and save as PDF
- A “How this is calculated” panel
- Runs in the browser, with no sign-in, server or AI

## Key decisions
| Decision | Why | What we give up |
|---|---|---|
| An estimator using formulas, no AI | The question is plain maths, and anyone can check it | No suggested inputs or advice |
| No database | A basic version does not need to store anything | Work is lost on closing unless exported |
| No sign-in | Nothing about the user is stored | No personal history |
| Servers can come later | History and portfolio management may need them | Not available now |
| Time value and real money shown separately | Saved time is not saved cash | Two results to explain |
| Open with a made-up example | People can see how it works at once | They must replace the numbers |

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

## Definitions
| Term | Meaning |
|---|---|
| Months of use | Project length minus time to build |
| Net hours saved | Hours by hand, minus checking and upkeep hours |
| Build cost | Development hours × hourly cost, plus extra one-time spending |
| Net monthly benefit | Value of net hours saved, minus running costs and any fixed upkeep cost |
| Time value | Net monthly benefit × months of use, minus build cost |
| Real money | (Payments stopped − running costs − fixed upkeep cost) × months of use, minus extra one-time spending |
| Payback | The month, counted from project start, when benefit covers build cost |

Real money assumes existing staff build and maintain the automation, so their time is not new spending. If you hire or pay someone to build it, enter that under extra one-time spending and set development time so it is not counted twice.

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

## Success measures
These are targets, not results.

| Measure | Target |
|---|---|
| Correct maths | The example inputs give the example answers |
| Understanding | 3 of 3 testers explain, without help, what ROI means and why time saved is not money saved |
| Decision | 3 of 3 testers say whether to automate, and why |
| Speed | A tester with their numbers ready decides within 5 minutes |

## Risks
| Risk | How we handle it |
|---|---|
| People guess inputs such as minutes per task | Say results are estimates; suggest timing the task a few times |
| Upkeep is underestimated | Try a higher upkeep figure before deciding |
| Failures, setup delays and quality benefits are not counted | State this on screen |
| Reuse is overstated by simply extending the project | Count only projects likely to use it, and add adapting costs |
| A poor ROI is read as “never automate” | The result covers cost and time only; other reasons may matter |
| Private project details end up in the tool or repository | Use no Ubisoft data, code or internal names |

## What’s next
To be added later.
