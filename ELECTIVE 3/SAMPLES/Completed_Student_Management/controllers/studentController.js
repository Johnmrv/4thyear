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
