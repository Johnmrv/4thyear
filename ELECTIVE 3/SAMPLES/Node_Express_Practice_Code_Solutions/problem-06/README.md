# Problem 6 — Persistent Student REST API with JSON Storage

Build a Student Records API suitable for a laboratory demo. It must implement full CRUD using `/api/students`: list all students, create a student, retrieve one by UUID, replace a student with PUT, and delete a student. Each record must contain `id`, `name`, `course`, `grade`, and timestamps. Data must survive a server restart by being stored in `data/students.json`. Use asynchronous file methods, `express.Router()`, a controller, a model/data layer, `uuid`, `cors`, and `morgan`.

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
- `data/students.json`
- `models/studentModel.js`
- `controllers/studentsController.js`
- `routes/students.js`

## Coverage

Asynchronous JSON file persistence, Router, controllers, model layer, CRUD, uuid, cors, morgan, chalk, validation and centralized errors

## Test ideas

- GET `/api/students`.
- POST JSON with `name`, `course`, and `grade`.
- Use the returned UUID for GET, PUT, and DELETE.
- Restart the server and check that the data remains in `data/students.json`.

## Notes

Run the server from the project folder and keep `data/students.json` valid JSON.
The `mutationQueue` coordinates mutations only inside this running Node process.
The sample uses CommonJS-compatible `uuid@9` and `chalk@4`; those versions match `require()` usage.
