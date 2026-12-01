# Problem 2 — Native HTTP Student Directory

Before using Express, create a small server with Node’s built-in `http` module. The server must answer `GET /` with a welcome message, answer `GET /api/students` with the contents of a local JSON file, return a JSON 404 for unknown paths, and reject unsupported HTTP methods with status 405. The server must not use Express.

## Run it

1. Install Node.js LTS.
2. Open a terminal in this folder.
3. Run:

```bash
npm install
npm start
```

## Files

- `server.js`
- `students.json`

## Coverage

Built-in http, URL parsing, request methods, response status codes and headers, asynchronous fs, JSON data

## Test ideas

- Open `http://localhost:3000/`.
- Open `http://localhost:3000/api/students`.
- Request an unknown path to see a 404.

## Notes

The native `http` module is built in; no Express installation is required.
Every response path must eventually call `response.end()` or the client may continue waiting.
This mini-server only reads data; it intentionally does not implement POST/PUT/DELETE.
