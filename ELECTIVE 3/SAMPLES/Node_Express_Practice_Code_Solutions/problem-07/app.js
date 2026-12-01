const express = require('express');
const path = require('node:path');

const app = express();
const port = Number(process.env.PORT) || 3000;

app.set('view engine', 'ejs');
app.set('views', path.join(__dirname, 'views'));
app.use(express.urlencoded({ extended: false }));

let courses = [
    { id: 1, name: 'Node.js Fundamentals', active: true },
    { id: 2, name: 'Express Routing', active: true },
    { id: 3, name: 'EJS Templates', active: false }
];
let nextId = 4;

app.get('/', (req, res) => {
    res.redirect('/courses');
});

app.get('/courses', (req, res) => {
    res.render('courses', {
        title: 'Course Dashboard',
        studentName: 'John',
        courses
    });
});

app.get('/courses/new', (req, res) => {
    res.render('course-form', {
        title: 'Add a Course',
        error: ''
    });
});

app.post('/courses', (req, res) => {
    const name = typeof req.body.name === 'string' ? req.body.name.trim() : '';

    if (!name) {
        return res.status(400).render('course-form', {
            title: 'Add a Course',
            error: 'Course name is required.'
        });
    }

    courses.push({ id: nextId++, name, active: true });
    return res.redirect('/courses');
});

app.use((req, res) => {
    res.status(404).send('Page not found.');
});

app.listen(port, () => {
    console.log(`Course Dashboard listening at http://localhost:${port}`);
});