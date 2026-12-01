# Problem 3 — Event-Driven Activity Logger

Create a small auditing utility for a student laboratory. Other parts of the program should be able to announce actions such as `APP_STARTED`, `STUDENT_ADDED`, and `STUDENT_DELETED`. An `EventEmitter` listener must attach a unique ID, timestamp, and host name, then append one JSON record per line to `logs/activity.log`. Print successful log messages in green and errors in red.

## Run it

1. Install Node.js LTS.
2. Open a terminal in this folder.
3. Run:

```bash
npm install
npm start
```

## Files

- `activity-logger.js`

## Coverage

events.EventEmitter, asynchronous append-only fs, path, os, UUID, Chalk, npm packages

## Test ideas

- Run `npm start`.
- Inspect `logs/activity.log`; each line should be a JSON object.

## Notes

Install third-party packages with npm; `events`, `fs`, `path`, and `os` are Node.js built-ins.
An EventEmitter listener is not a separate process or server; it is a callback registered on an object.
The queue in this exercise serializes this process’s writes, not writes from other running program instances.
