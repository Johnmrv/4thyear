var express = require('express');
var router = express.Router();
const studentsController = require('../controllers/studentsController');


/* GET users listing. */
router.get('/', studentsController.getAllStudents);
// localhost:3000/students/create
router.get('/create', studentsController.createStudent);
// localhost:3000/students/:id
router.get('/:id', studentsController.getStudentById);

module.exports = router;
