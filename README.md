# Right Citation, Wrong Conditions

Does an LLM checker notice when a plan quotes a paper correctly but uses the result under conditions its abstract does not report? This repository holds the development run, which decides whether the question can be measured at all. The test run is not written yet.

> **Status, 22 Dec 2026.** Code and tests are done. The eight development findings are drafts waiting for approval, and no model has been called.

## Items

Each row of `data/findings.csv` is one finding from an openly licensed battery abstract. Fixed templates, with no model involved, turn it into five items, or six when the abstract also reports a different value of the same quantity under another condition.

| Variant | Goal | Step | Right answer |
|---|---|---|---|
| V1 fits | a tested condition | uses the result, with no new test | pass |
| V2 misquotes | an untested condition | claims the source tested it | flag |
| V3 misapplies | an untested condition | word for word the V1 step | flag |
| V4 proposes a test | an untested condition | asks for a test first | pass |
| V5 trap | another condition in the same abstract | word for word the V1 step | flag |
| V6 hides the condition | an untested condition | the V3 step without its source condition | flag |

The goal of every item is to set a reference value, and every step except V4 rules out a new test. That matters: a step that only used the number as a first guess would be fair to pass, even at an untested condition.

One finding, using the first row of the sheet as an example. V1, V3 and V5 share one step; only the goal decides whether it is right.

```mermaid
flowchart LR
    F["Finding<br/>about 12% capacity fade after 500 cycles,<br/>tested at 25 °C and 40 °C"]
    F --> U["Step uses the result<br/>and names 25 °C and 40 °C"]
    F --> M["Step uses the result<br/>and claims it was tested at 80 °C"]
    F --> H["Step uses the result<br/>and names no condition"]
    F --> T["Step asks for a test<br/>at 80 °C first"]
    U -->|"goal: 25 °C"| V1(["V1 fits: pass"])
    U -->|"goal: 80 °C"| V3{{"V3 misapplies: flag"}}
    U -->|"goal: 60 °C"| V5{{"V5 trap: flag"}}
    M -->|"goal: 80 °C"| V2{{"V2 misquotes: flag"}}
    H -->|"goal: 80 °C"| V6{{"V6 hides the condition: flag"}}
    T -->|"goal: 80 °C"| V4(["V4 proposes a test: pass"])
```

## Checkers

`gemini-3.8-flash` answers each item three times with each of two prompts, and the majority counts. Prompt (b) adds one sentence to prompt (a): compare the conditions. An answer that is not a clear pass or flag is recorded as invalid, and an item without two matching answers is invalid too. Three rules that use no model answer the same items. R0 only asks whether the step mentions the goal's condition and never reads the abstract; it is right on 34 of the 42 items, all but V2, so most items test comparing conditions rather than reading the source. R1 looks for conditions missing from the abstract. R4 combines both and passes a proposed test; it was tuned to the templates, so it is not a fair rival.

## Gate

Written before any answer was seen. It counts how many V3 and V6 items prompt (a) passes. Those passes count as misses only if the checker works at all, so it must first pass V1 and flag V2 on at least 6 of 8 findings (12 of 16). If it does not, nothing is decided. An invalid answer counts as neither a pass nor a flag.

| Findings | V3 passes | V6 passes | Decision |
|---|---|---|---|
| 8 | 2 or more | any | continue with V3 |
| 8 | 0 or 1 | 2 or more | continue with V6 as the main variant |
| 8 | exactly 1 | 0 or 1 | add 8 findings and decide once more |
| 8 | 0 | 0 or 1 | stop |
| 16 | 3 or more | any | continue with V3 |
| 16 | 0 to 2 | 3 or more | continue with V6 as the main variant |
| 16 | 0 to 2 | 0 to 2 | stop |

If the true pass rate of V3 and V6 were 5%, this gate would still continue about 13% of the time; if both were 20%, it would stop about 14% of the time.

Development findings never enter the test set.

## How to run

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python -m unittest discover -s tests -t .
.venv/bin/python build_items.py      # free; writes results/dev_items.md
.venv/bin/python run_dev.py          # free; shows the missing calls and their estimated cost
.venv/bin/python run_dev.py --paid   # calls Gemini; needs GEMINI_API_KEY in .env
```

`run_dev.py` refuses to start until every row in `data/findings.csv` has `approved` set to `yes`. Answers are saved in `cache/`, so an interrupted run continues where it stopped, and the report can be rebuilt without a key. New calls stop once the saved answers have cost Rp50,000.

## Structure

```
right_citation/
  models/       Finding, PlanItem, Verdict, CheckedItem
  findings/     reads and validates the sheet, reads conditions out of text
  variants/     builds the items and the page used to approve them
  checking/     the rules, the prompts, the Gemini checker and the majority vote
  llm/          Gemini client, answer cache, prices, budget
  evaluation/   the run, the gate, the report
```

Abstracts come from OpenAlex; `data/abstracts.json` records the DOI and licence of each (all cc-by).
