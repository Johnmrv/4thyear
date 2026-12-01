# Problem 4 — Express Middleware and Response Methods

Build an Express server for a small campus help desk. It must log each HTTP request, enable cross-origin requests, parse JSON and URL-encoded bodies, record the time each request started, serve a public file, and demonstrate `res.send()`, `res.json()`, `res.status()`, and `res.redirect()`. It must return a JSON 404 for unknown endpoints and use four-argument error-handling middleware for unexpected errors.

## Run it

1. Install Node.js LTS.
2. Open a terminal in this folder.
3. Run:

```bash
npm install
npm start
```

## Files

- `app.js`
- `public/notice.txt`

## Coverage

Express setup, middleware order, cors, morgan, express.json, express.urlencoded, express.static, custom middleware, responses, 404/error handling

## Test ideas

- Try `/`, `/welcome`, `/old-home`, `/api/status`, `/notice.txt`, and `/api/trigger-error`.
- POST JSON to `/api/echo`.

## Notes

`res.status()` alone only sets a status; a handler should still send or otherwise finish the response.
CORS permits browser code from other origins to make eligible requests; it is not authentication.
Avoid exposing full stack traces to public clients in production. This exercise logs details on the server and returns a generic 500 message.
