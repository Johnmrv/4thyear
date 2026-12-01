const express = require('express');
const studentsController = require('../controllers/studentsController');

const router = express.Router();

router.route('/')
    .get(studentsController.listStudents)
    .post(studentsController.createStudent);

router.route('/:id')
    .get(studentsController.getStudent)
    .put(studentsController.replaceStudent)
    .delete(studentsController.deleteStudent);

module.exports = router;