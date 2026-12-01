const fs = require("fs");
const path = require("path");
const { v4: uuidv4 } = require("uuid");

const filePath = path.join(__dirname, "../data/students.json");

function getStudents() {
    const data = fs.readFileSync(filePath, "utf8");
    return JSON.parse(data);
}

function saveStudents(students) {
    fs.writeFileSync(filePath, JSON.stringify(students, null, 2));
}

exports.getAllStudents = (req, res) => {
    const students = getStudents();
    res.json(students);
};

exports.getStudent = (req, res) => {
    const students = getStudents();

    const student = students.find(
        s => s.id === req.params.id
    );

    if (!student) {
        return res.status(404).json({
            message: "Student not found"
        });
    }

    res.json(student);
};

exports.addStudent = (req, res) => {
    const { name, course, year, email } = req.body;

    if (!name || !course || !year || !email) {
        return res.status(400).json({
            message: "All fields are required"
        });
    }

    const yearNumber = Number(year);

    // if (!Number.isInteger(yearNumber) ||
    //     yearNumber < 1 || yearNumber > 6) {
    //     return res.status(400).json({
    //         message: "Year must be 1 to 6"
    //     });
    // }

    const students = getStudents();

    const newStudent = {
        id: uuidv4(),
        name: name,
        course: course,
        year: yearNumber,
        email: email
    };

    students.push(newStudent);
    saveStudents(students);

    res.status(201).json({
        message: "Student added successfully",
        student: newStudent
    });
};

exports.updateStudent = (req, res) => {
    const students = getStudents();

    const index = students.findIndex(
        s => s.id === req.params.id
    );

    if (index === -1) {
        return res.status(404).json({
            message: "Student not found"
        });
    }

    const { name, course, year, email } = req.body;

    // if (!name || !course || !year || !email) {
    //     return res.status(400).json({
    //         message: "All fields are required"
    //     });
    // }

    const yearNumber = Number(year);

    // if (!Number.isInteger(yearNumber) ||
    //     yearNumber < 1 || yearNumber > 6) {
    //     return res.status(400).json({
    //         message: "Year must be 1 to 6"
    //     });
    // }

    students[index] = {
        id: students[index].id,
        name: name,
        course: course,
        year: yearNumber,
        email: email
    };

    saveStudents(students);

    res.json({
        message: "Student updated successfully",
        student: students[index]
    });
};

exports.deleteStudent = (req, res) => {
    const students = getStudents();

    const index = students.findIndex(
        s => s.id === req.params.id
    );

    if (index === -1) {
        return res.status(404).json({
            message: "Student not found"
        });
    }

    const deletedStudent = students.splice(index, 1)[0];

    saveStudents(students);

    res.json({
        message: "Student deleted successfully",
        student: deletedStudent
    });
};