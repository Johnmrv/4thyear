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
