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
