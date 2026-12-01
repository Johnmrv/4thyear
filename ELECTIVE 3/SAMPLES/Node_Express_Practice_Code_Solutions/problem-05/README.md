# Problem 5 — Mountable Book Routes and Controllers (In-Memory CRUD)

Create a Books API with a modular architecture. The application must mount a router at `/api/books`. The controller must list all books, retrieve one book by ID, create a book, replace a book using PUT, and delete a book. Every API response must be JSON and should use suitable HTTP status codes. For this exercise, data can be kept in memory.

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
- `routes/books.js`
- `controllers/booksController.js`

## Coverage

express.Router, route mounting, controller pattern, REST methods GET/POST/PUT/DELETE, JSON responses, status codes

## Test ideas

- GET `/api/books`.
- POST JSON to `/api/books` with `title` and `author`.
- Test GET, PUT, and DELETE using a book ID. Data resets after restart.

## Notes

A controller should not need to know where the router is mounted.
PUT in this example requires both title and author; partial updates would normally use PATCH or an explicitly documented PUT contract.
Do not send two responses for one request. Return immediately after validation errors.
