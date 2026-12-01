# Completed Student Management Practice Project

This is a beginner-friendly completion of the original Student Management API. It keeps the original CRUD operations and third-party packages, then adds the missing exam topics without adding a database or complicated architecture.

## Coverage

- CommonJS modules with `require()` and `module.exports`
- Built-in modules: `fs`, `path`, `http`, `events`, and `os`
- Express server, routes, middleware, 404 handling, and error-handling middleware
- Response methods: `res.json()`, `res.status()`, `res.send()`, `res.redirect()`, and `res.render()`
- Mountable routes with `express.Router()`
- Controller pattern in `controllers/studentController.js`
- RESTful CRUD: GET, POST, PUT, DELETE
- Asynchronous JSON file persistence
- EJS locals, conditionals, loops, and partials
- Third-party packages: `cors`, `morgan`, `uuid`, and `chalk`
- NPM dependencies and start script

## 1. Install and run

Install a recent LTS version of Node.js, open a terminal in this folder, then run:

```bash
npm install
npm start
```

Open `http://localhost:3000` in a browser.

## 2. Web pages

- `http://localhost:3000/` - EJS home page
- `http://localhost:3000/students` - EJS form and student list
- `http://localhost:3000/about` - plain text response using `res.send()`
- `http://localhost:3000/health` - health response using `res.status()` and `res.send()`
- `http://localhost:3000/api/system` - information from the `os` and `process` modules

The form sends URL-encoded data to `POST /students`. After saving a student, the server uses `res.redirect('/students')`.

## 3. REST API

Base route: `http://localhost:3000/api/students`

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/students` | Get all students |
| GET | `/api/students/:id` | Get one student |
| POST | `/api/students` | Add a student |
| PUT | `/api/students/:id` | Replace a student's editable fields |
| DELETE | `/api/students/:id` | Delete a student |

For POST and PUT, select JSON in Postman and send a body such as:

```json
{
  "name": "Maria Santos",
  "course": "BS Information Technology",
  "year": 2,
  "email": "maria@example.com"
}
```

`year` must be a whole number from 1 through 6. The response for POST includes a generated UUID; use that returned `id` for GET-by-ID, PUT, and DELETE.

## 4. Folder structure

```text
Completed_Student_Management/
├── app.js
├── package.json
├── data/
│   ├── students.json
│   └── activity.log
├── models/
│   └── studentModel.js
├── controllers/
│   └── studentController.js
├── routes/
│   ├── studentRoutes.js
│   └── pageRoutes.js
├── utils/
│   └── activityLogger.js
├── views/
│   ├── index.ejs
│   ├── students.ejs
│   └── partials/
│       ├── header.ejs
│       └── footer.ejs
└── public/
    └── style.css
```

## 5. Why each added file exists

- `models/studentModel.js`: keeps asynchronous JSON reading and writing in one place.
- `controllers/studentController.js`: contains request-handling and student logic, apart from route definitions.
- `routes/studentRoutes.js`: demonstrates `express.Router()` and the API endpoints.
- `routes/pageRoutes.js`: handles the EJS pages and the HTML form.
- `utils/activityLogger.js`: demonstrates `EventEmitter`; student changes emit an event, which is logged to `data/activity.log`.
- `views/*.ejs`: demonstrates dynamic locals, loops, conditionals, and reusable partials.
- `app.js`: configures middleware, mounts the routers, exposes the OS information endpoint, and creates the server using `http.createServer(app)`.

## Important notes

- `data/students.json` must remain valid JSON. It begins as an empty array (`[]`).
- This is a classroom practice application, not a production-ready service. It does not include authentication, authorization, or protection against simultaneous writes to the same JSON file.
- The code uses CommonJS to match the style in the provided PowerPoints.
