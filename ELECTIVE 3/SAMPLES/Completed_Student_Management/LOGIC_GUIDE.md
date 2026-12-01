# Logic Guide: Completed Student Management Project

## 1. Request flow

1. A request reaches `app.js`.
2. Express middleware parses JSON or form data, enables CORS, logs requests with Morgan, and serves files from `public/`.
3. The request-time middleware adds `req.requestTime`.
4. `/api/students` requests are passed to `studentRoutes`; page requests are passed to `pageRoutes`.
5. A route calls a controller function.
6. The controller validates input, calls the model to read or write `students.json`, and sends a response.
7. Successful create, update, and delete actions emit a custom event. The event listener appends an entry to `activity.log`.

## 2. Why use a model, controller, and router?

- The model deals with JSON file operations.
- The controller deals with the request, validation, and response.
- The router maps an HTTP method and URL to the correct controller function.

This makes the application easier to follow than keeping every endpoint in `app.js`.

## 3. How the built-in modules are used

- `fs`: reads/writes `students.json` and appends activity records.
- `path`: builds paths relative to the project, avoiding hard-coded Windows or Linux separators.
- `http`: creates the HTTP server using `http.createServer(app)`.
- `events`: `EventEmitter` emits a `studentActivity` event after a student is changed.
- `os`: provides platform, architecture, CPU count, and memory data for `/api/system`.
- `process`: provides Node.js version and process ID.

## 4. Response methods

- `res.json(value)`: sends JSON, primarily for the REST API.
- `res.status(code)`: sets the HTTP response status before sending the response.
- `res.send(text)`: sends a plain-text response for `/health` and `/about`.
- `res.redirect('/students')`: sends the browser to the student page after a successful form submission.
- `res.render('students', locals)`: renders an EJS file using the data passed by the controller.

## 5. EJS syntax used

- `<%= value %>` outputs escaped data, such as a student's name.
- `<% if (...) { %> ... <% } %>` runs conditional logic without directly outputting the JavaScript.
- `<% students.forEach(...) { %> ... <% }) %>` loops through student records.
- `<%- include('partials/header', { title: title }) %>` includes a reusable template partial.

## 6. CRUD behavior

- GET all: read the array and return it with status 200.
- GET one: find a record by `id`; return 404 if it does not exist.
- POST: validate, create a UUID, append the record, save the array, then return status 201.
- PUT: validate, find the existing record, update its editable fields, save, then return status 200.
- DELETE: find the record, remove it with `splice()`, save, and return a confirmation. Missing IDs return 404.

## 7. Middleware order

Middleware is registered before routes so it runs for incoming requests. The not-found middleware follows the routes. The four-parameter error-handling middleware is placed last, allowing Express to pass errors to it.
