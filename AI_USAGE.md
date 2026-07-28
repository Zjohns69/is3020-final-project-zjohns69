# AI Improvement Record

## Original Development

Explain how you developed the original version and describe any AI assistance used before the first required commit. AI use during this stage should be minimal.

## AI Tools Used

* Google Gemini

## Improvements Requested
* Asked for an example and how to save and load data using the json module so students information will be stored
* Asked how to implement try/except statements 
* Asked for help formatting the CLI menu (using divider lines, headers, and clear prompts) to make it easy to read
* Requested help formatting proper docstrings and comments
## Changes Accepted 

*Accepted using `json.dump()` and `json.load()` to save data to a local JSON file so grades don't reset every time the program closes
*Accepted adding visual dividers (`~~`) and clear prompt spacing so the command-line interface looks organized
*Accepted wrapping menu options and score inputs in `try/except` blocks to prevent the program from crashing on invalid inputs

For each major accepted change, explain what changed, why you accepted it, and how you verified that you understood it.

## Changes Rejected or Revised

** Revised (`===`) boarders to (`~~~~`)

## What I Learned

* How to handle file saving and loading in Python using the `json` module.
* How to use `try/except` blocks to handle invalid user inputs gracefully without crashing the program.
* How to organize code docstrings, and comments to build a clear and readable terminal program.
