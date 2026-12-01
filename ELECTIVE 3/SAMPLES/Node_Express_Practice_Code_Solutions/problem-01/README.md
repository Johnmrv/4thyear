# Problem 1 — Command-Line System Report Generator

A campus IT assistant needs a command-line tool that records basic information about the computer running a Node.js script. The program must accept an optional report label, collect operating-system and process information, create a reports directory if it does not exist, save the report as formatted JSON, then read the saved file back and confirm the result. It must use asynchronous file operations and report errors without crashing silently.

## Run it

1. Install Node.js LTS.
2. Open a terminal in this folder.
3. Run:

```bash
npm install
npm start
```

## Files

- `system-report.js`

## Coverage

Node.js runtime, process arguments, os, path, asynchronous fs, JSON serialization, error handling

## Test ideas

- Run `npm start`.
- Try `npm start -- "PSU Laboratory Computer"`.
- Open `reports/system-report.json`.

## Notes

`fs/promises` methods are asynchronous and are used with `await` inside an `async` function.
Do not confuse `process.cwd()` with `__dirname`.
The report is a snapshot; the exact values are machine-dependent.
