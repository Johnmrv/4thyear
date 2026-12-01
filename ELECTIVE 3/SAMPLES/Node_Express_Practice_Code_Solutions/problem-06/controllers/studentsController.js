const { v4: uuidv4 } = require('uuid');
const studentModel = require('../models/studentModel');

function validateStudent(body) {
    const source = body || {};
    const name = typeof source.name === 'string' ? source.name.trim() : '';
    const course = typeof source.course === 'string' ? source.course.trim() : '';
    const gradeText = source.grade;
    const grade = Number(gradeText);
    const errors = [];

    if (!name) errors.push('Name is required.');
    if (!course) errors.push('Course is required.');
    if (gradeText === undefined || gradeText === null || String(gradeText).trim() === '' ||
        !Number.isFinite(grade) || grade < 0 || grade > 100) {
        errors.push('Grade must be a number from 0 to 100.');
    }

    return { errors, values: { name, course, grade } };
}

async function listStudents(req, res, next) {
    try {
        const students = await studentModel.getAll();
        res.status(200).json(students);
    } catch (error) {
        next(error);
    }
}

async function getStudent(req, res, next) {
    try {
        const student = await studentModel.getById(req.params.id);
        if (!student) {
            return res.status(404).json({ error: 'Student not found.' });
        }
        return res.status(200).json(student);
    } catch (error) {
        return next(error);
    }
}

async function createStudent(req, res, next) {
    const { errors, values } = validateStudent(req.body);
    if (errors.length) {
        return res.status(400).json({ errors });
    }

    try {
        const now = new Date().toISOString();
        const student = {
            id: uuidv4(),
            ...values,
            createdAt: now,
            updatedAt: now
        };
        await studentModel.create(student);
        return res.status(201).json(student);
    } catch (error) {
        return next(error);
    }
}

async function replaceStudent(req, res, next) {
    const { errors, values } = validateStudent(req.body);
    if (errors.length) {
        return res.status(400).json({ errors });
    }

    try {
        const updatedStudent = await studentModel.replaceById(req.params.id, values);
        if (!updatedStudent) {
            return res.status(404).json({ error: 'Student not found.' });
        }
        return res.status(200).json(updatedStudent);
    } catch (error) {
        return next(error);
    }
}

async function deleteStudent(req, res, next) {
    try {
        const deletedStudent = await studentModel.removeById(req.params.id);
        if (!deletedStudent) {
            return res.status(404).json({ error: 'Student not found.' });
        }
        return res.status(200).json({
            message: 'Student deleted successfully.',
            student: deletedStudent
        });
    } catch (error) {
        return next(error);
    }
}

module.exports = {
    listStudents,
    getStudent,
    createStudent,
    replaceStudent,
    deleteStudent
};