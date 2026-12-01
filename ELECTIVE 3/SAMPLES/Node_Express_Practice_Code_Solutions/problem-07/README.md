# Problem 7 — EJS Course Dashboard with Form Submission

Build a simple Course Dashboard web application. The page must show a title, the name of the logged-in student, a list of courses, a conditional badge for active courses, and a message when no courses exist. Use reusable header and footer partials. Add a form that allows the user to submit a new course. Validate that the course name is not blank, display an error when it is blank, and redirect to the dashboard after a successful submission.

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
- `views/partials/header.ejs`
- `views/partials/footer.ejs`
- `views/courses.ejs`
- `views/course-form.ejs`

## Coverage

EJS view engine, res.render, locals, escaped output, conditional logic, loops, partials, URL-encoded forms, redirect after POST

## Test ideas

- Open `http://localhost:3000/courses`.
- Open `/courses/new` and submit a course name.
- Submit a blank name to see validation.
- Course data is in memory and resets after restart.

## Notes

Course data is in memory and resets on restart; combine this view layer with Problem 6’s model pattern if persistence is required.
Always use escaped EJS output (`<%=`) for user-provided text.
This uses `res.status(400).render(...)` to show a validation error in HTML, while the API exercises use JSON responses.
