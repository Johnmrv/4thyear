# Complete Source Code

This file reproduces the source files in the project ZIP. See `README.md` for setup and endpoint instructions, and `LOGIC_GUIDE.md` for the walkthrough.

---

## `package.json`

```json
{
  "name": "completed-student-management",
  "version": "1.0.0",
  "description": "Simple Node.js and Express exam practice project covering routes, controllers, EJS, JSON persistence, middleware, and built-in modules.",
  "main": "app.js",
  "scripts": {
    "start": "node app.js",
    "dev": "node app.js"
  },
  "dependencies": {
    "chalk": "4.1.2",
    "cors": "2.8.5",
    "ejs": "3.1.10",
    "express": "4.21.2",
    "morgan": "1.10.0",
    "uuid": "11.1.0"
  }
}
```

---

## `app.js`

```javascript
const express = require('express');
const http = require('http');
const path = require('path');
const os = require('os');
const cors = require('cors');
const morgan = require('morgan');
const chalk = require('chalk');

const studentRoutes = require('./routes/studentRoutes');
const pageRoutes = require('./routes/pageRoutes');

const app = express();
const PORT = 3000;

app.set('view engine', 'ejs');
app.set('views', path.join(__dirname, 'views'));

app.use(express.json());
app.use(express.urlencoded({ extended: true }));
app.use(cors());
app.use(morgan('dev'));
app.use(express.static(path.join(__dirname, 'public')));

app.use((req, res, next) => {
    req.requestTime = new Date().toLocaleString();
    next();
});

app.get('/health', (req, res) => {
    res.status(200).send('Student Management API is running.');
});

app.get('/api/system', (req, res) => {
    res.status(200).json({
        platform: os.platform(),
        architecture: os.arch(),
        cpuCount: os.cpus().length,
        totalMemoryMB: Math.round(os.totalmem() / 1024 / 1024),
        freeMemoryMB: Math.round(os.freemem() / 1024 / 1024),
        nodeVersion: process.version,
        processId: process.pid
    });
});

app.use('/api/students', studentRoutes);
app.use('/', pageRoutes);

app.use((req, res) => {
    res.status(404).json({ error: 'Route not found.' });
});

app.use((err, req, res, next) => {
    if (res.headersSent) return next(err);

    console.error(chalk.red(`Request error: ${err.message}`));
    const statusCode = err.status || 500;
    res.status(statusCode).json({
        error: statusCode === 400 ? 'Invalid request.' : 'Internal server error.'
    });
});

const server = http.createServer(app);

server.on('error', (err) => {
    console.error(chalk.red(`Server error: ${err.message}`));
});

server.listen(PORT, () => {
    console.log(chalk.green(`Student Management app is running at http://localhost:${PORT}`));
    console.log(chalk.cyan(`Process ID: ${process.pid} | Platform: ${os.platform()}`));
});
```

---

## `models/studentModel.js`

```javascript
const fs = require('fs').promises;
const path = require('path');

const dataFile = path.join(__dirname, '..', 'data', 'students.json');

async function readStudents() {
    const data = await fs.readFile(dataFile, 'utf8');
    return JSON.parse(data);
}

async function writeStudents(students) {
    await fs.writeFile(dataFile, JSON.stringify(students, null, 2), 'utf8');
}

module.exports = {
    readStudents,
    writeStudents
};
```

---

## `controllers/studentController.js`

```javascript
const { v4: uuidv4 } = require('uuid');
const { readStudents, writeStudents } = require('../models/studentModel');
const { logStudentActivity } = require('../utils/activityLogger');

function validateStudent(student = {}) {
    if (!student || typeof student !== 'object' || Array.isArray(student)) {
        return 'Request body must be a JSON object.';
    }

    const { name, course, year, email } = student;

    if (
        typeof name !== 'string' || !name.trim() ||
        typeof course !== 'string' || !course.trim() ||
        typeof email !== 'string' || !email.trim() ||
        year === undefined || year === null || year === ''
    ) {
        return 'Name, course, year, and email are required.';
    }

    const numericYear = Number(year);
    if (!Number.isInteger(numericYear) || numericYear < 1 || numericYear > 6) {
        return 'Year must be a number from 1 to 6.';
    }

    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email.trim())) {
        return 'Please provide a valid email address.';
    }

    return null;
}

function makeStudent(studentData) {
    return {
        id: uuidv4(),
        name: studentData.name.trim(),
        course: studentData.course.trim(),
        year: Number(studentData.year),
        email: studentData.email.trim()
    };
}

async function getAllStudents(req, res) {
    try {
        const students = await readStudents();
        res.status(200).json(students);
    } catch (err) {
        console.error(err.message);
        res.status(500).json({ error: 'Unable to read students data.' });
    }
}

async function getStudentById(req, res) {
    try {
        const students = await readStudents();
        const student = students.find(item => item.id === req.params.id);

        if (!student) {
            return res.status(404).json({ error: 'Student not found.' });
        }

        res.status(200).json(student);
    } catch (err) {
        console.error(err.message);
        res.status(500).json({ error: 'Unable to read students data.' });
    }
}

async function createStudent(req, res) {
    const validationError = validateStudent(req.body);
    if (validationError) {
        return res.status(400).json({ error: validationError });
    }

    try {
        const students = await readStudents();
        const student = makeStudent(req.body);
        students.push(student);
        await writeStudents(students);

        logStudentActivity('Added student', student);
        res.status(201).json(student);
    } catch (err) {
        console.error(err.message);
        res.status(500).json({ error: 'Unable to save student data.' });
    }
}

async function updateStudent(req, res) {
    const validationError = validateStudent(req.body);
    if (validationError) {
        return res.status(400).json({ error: validationError });
    }

    try {
        const students = await readStudents();
        const index = students.findIndex(item => item.id === req.params.id);

        if (index === -1) {
            return res.status(404).json({ error: 'Student not found.' });
        }

        students[index] = {
            ...students[index],
            name: req.body.name.trim(),
            course: req.body.course.trim(),
            year: Number(req.body.year),
            email: req.body.email.trim()
        };

        await writeStudents(students);
        logStudentActivity('Updated student', students[index]);
        res.status(200).json(students[index]);
    } catch (err) {
        console.error(err.message);
        res.status(500).json({ error: 'Unable to update student data.' });
    }
}

async function deleteStudent(req, res) {
    try {
        const students = await readStudents();
        const index = students.findIndex(item => item.id === req.params.id);

        if (index === -1) {
            return res.status(404).json({ error: 'Student not found.' });
        }

        const deletedStudent = students.splice(index, 1)[0];
        await writeStudents(students);

        logStudentActivity('Deleted student', deletedStudent);
        res.status(200).json({
            message: 'Student deleted successfully.',
            student: deletedStudent
        });
    } catch (err) {
        console.error(err.message);
        res.status(500).json({ error: 'Unable to delete student data.' });
    }
}

async function showHomePage(req, res) {
    res.render('index', {
        title: 'Student Management',
        requestTime: req.requestTime
    });
}

async function showStudentsPage(req, res) {
    try {
        const students = await readStudents();
        res.render('students', {
            title: 'Student Records',
            students,
            error: null
        });
    } catch (err) {
        console.error(err.message);
        res.status(500).send('Unable to load student records. Check data/students.json.');
    }
}

async function addStudentFromForm(req, res) {
    const validationError = validateStudent(req.body);

    if (validationError) {
        try {
            const students = await readStudents();
            return res.status(400).render('students', {
                title: 'Student Records',
                students,
                error: validationError
            });
        } catch (err) {
            return res.status(500).send('Unable to load student records.');
        }
    }

    try {
        const students = await readStudents();
        const student = makeStudent(req.body);
        students.push(student);
        await writeStudents(students);
        logStudentActivity('Added student from web form', student);
        res.redirect('/students');
    } catch (err) {
        console.error(err.message);
        res.status(500).send('Unable to save student data.');
    }
}

module.exports = {
    getAllStudents,
    getStudentById,
    createStudent,
    updateStudent,
    deleteStudent,
    showHomePage,
    showStudentsPage,
    addStudentFromForm
};
```

---

## `routes/studentRoutes.js`

```javascript
const express = require('express');
const router = express.Router();
const studentController = require('../controllers/studentController');

router.get('/', studentController.getAllStudents);
router.get('/:id', studentController.getStudentById);
router.post('/', studentController.createStudent);
router.put('/:id', studentController.updateStudent);
router.delete('/:id', studentController.deleteStudent);

module.exports = router;
```

---

## `routes/pageRoutes.js`

```javascript
const express = require('express');
const router = express.Router();
const studentController = require('../controllers/studentController');

router.get('/', studentController.showHomePage);
router.get('/students', studentController.showStudentsPage);
router.post('/students', studentController.addStudentFromForm);
router.get('/about', (req, res) => {
    res.send('Student Management is a simple Node.js and Express practice application.');
});

module.exports = router;
```

---

## `utils/activityLogger.js`

```javascript
const EventEmitter = require('events');
const fs = require('fs').promises;
const path = require('path');
const chalk = require('chalk');

const activityEmitter = new EventEmitter();
const logFile = path.join(__dirname, '..', 'data', 'activity.log');

activityEmitter.on('studentActivity', async (activity) => {
    const line = `${new Date().toISOString()} | ${activity.action} | ${activity.student.name} (${activity.student.id})\n`;

    try {
        await fs.appendFile(logFile, line, 'utf8');
        console.log(chalk.cyan(`[EVENT] ${activity.action}: ${activity.student.name}`));
    } catch (err) {
        console.error(chalk.red(`Could not write activity log: ${err.message}`));
    }
});

function logStudentActivity(action, student) {
    activityEmitter.emit('studentActivity', { action, student });
}

module.exports = { logStudentActivity };
```

---

## `views/partials/header.ejs`

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title><%= title %></title>
    <link rel="stylesheet" href="/style.css">
</head>
<body>
<header class="site-header">
    <h1>Student Management</h1>
    <nav>
        <a href="/">Home</a>
        <a href="/students">Students</a>
        <a href="/about">About</a>
        <a href="/api/students">Student API</a>
    </nav>
</header>
<main class="container">
```

---

## `views/partials/footer.ejs`

```html
</main>
<footer class="site-footer">
    <p>Node.js and Express laboratory practice</p>
</footer>
</body>
</html>
```

---

## `views/index.ejs`

```html
<%- include('partials/header', { title: title }) %>
<section class="panel">
    <h2>Welcome</h2>
    <p>This application demonstrates Express routing, middleware, RESTful CRUD, JSON file storage, and EJS templates.</p>
    <p><strong>Page generated:</strong> <%= requestTime %></p>
    <p><a class="button-link" href="/students">View student records</a></p>
    <p><a class="button-link secondary" href="/api/system">View system information (JSON)</a></p>
</section>
<%- include('partials/footer') %>
```

---

## `views/students.ejs`

```html
<%- include('partials/header', { title: title }) %>
<section class="panel">
    <h2>Add a Student</h2>
    <% if (error) { %>
        <p class="error"><%= error %></p>
    <% } %>
    <form action="/students" method="POST" class="student-form">
        <label for="name">Name</label>
        <input id="name" name="name" type="text" required>

        <label for="course">Course</label>
        <input id="course" name="course" type="text" required>

        <label for="year">Year level (1 to 6)</label>
        <input id="year" name="year" type="number" min="1" max="6" step="1" required>

        <label for="email">Email</label>
        <input id="email" name="email" type="email" required>

        <button type="submit">Add Student</button>
    </form>
</section>

<section class="panel">
    <h2>Student Records</h2>
    <% if (students.length === 0) { %>
        <p>No students have been added yet.</p>
    <% } else { %>
        <div class="table-wrap">
            <table>
                <thead>
                    <tr>
                        <th>Name</th>
                        <th>Course</th>
                        <th>Year</th>
                        <th>Email</th>
                        <th>ID</th>
                    </tr>
                </thead>
                <tbody>
                    <% students.forEach(function(student) { %>
                        <tr>
                            <td><%= student.name %></td>
                            <td><%= student.course %></td>
                            <td><%= student.year %></td>
                            <td><%= student.email %></td>
                            <td class="id-cell"><%= student.id %></td>
                        </tr>
                    <% }) %>
                </tbody>
            </table>
        </div>
    <% } %>
</section>
<%- include('partials/footer') %>
```

---

## `public/style.css`

```css
* {
    box-sizing: border-box;
}

body {
    margin: 0;
    font-family: Arial, sans-serif;
    line-height: 1.5;
    background: #f4f6f8;
    color: #202832;
}

.site-header {
    padding: 20px;
    background: #203a5f;
    color: white;
}

.site-header h1 {
    margin: 0 0 10px;
}

nav {
    display: flex;
    flex-wrap: wrap;
    gap: 16px;
}

nav a {
    color: white;
    text-decoration: none;
}

.container {
    width: min(1000px, 92%);
    margin: 24px auto;
}

.panel {
    margin-bottom: 20px;
    padding: 20px;
    background: white;
    border-radius: 8px;
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.06);
}

.student-form {
    display: grid;
    gap: 8px;
    max-width: 480px;
}

input {
    width: 100%;
    margin-bottom: 8px;
    padding: 10px;
    border: 1px solid #bcc5d0;
    border-radius: 4px;
}

button,
.button-link {
    display: inline-block;
    width: fit-content;
    padding: 10px 14px;
    border: 0;
    border-radius: 4px;
    background: #245da8;
    color: white;
    text-decoration: none;
    cursor: pointer;
}

.button-link.secondary {
    background: #526273;
}

.error {
    padding: 10px;
    background: #ffe8e8;
    color: #8b1717;
    border-radius: 4px;
}

.table-wrap {
    overflow-x: auto;
}

table {
    width: 100%;
    border-collapse: collapse;
}

th,
td {
    padding: 10px;
    border-bottom: 1px solid #e0e5eb;
    text-align: left;
}

.id-cell {
    min-width: 220px;
    overflow-wrap: anywhere;
    font-size: 12px;
}

.site-footer {
    padding: 16px;
    color: #576575;
    text-align: center;
}
```

---

## `data/students.json`

```json
[]
```
