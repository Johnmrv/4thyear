const fs = require('node:fs/promises');
const path = require('node:path');

const dataDirectory = path.join(__dirname, '..', 'data');
const dataPath = path.join(dataDirectory, 'students.json');
const temporaryPath = `${dataPath}.tmp`;
let mutationQueue = Promise.resolve();

async function readFromDisk() {
    let contents;
    try {
        contents = await fs.readFile(dataPath, 'utf8');
    } catch (error) {
        if (error.code === 'ENOENT') {
            return [];
        }
        throw error;
    }

    let students;
    try {
        students = JSON.parse(contents);
    } catch (error) {
        const dataError = new Error('The student data file contains invalid JSON.');
        dataError.status = 500;
        throw dataError;
    }

    if (!Array.isArray(students)) {
        const dataError = new Error('The student data file must contain a JSON array.');
        dataError.status = 500;
        throw dataError;
    }

    return students;
}

async function saveToDisk(students) {
    await fs.mkdir(dataDirectory, { recursive: true });
    await fs.writeFile(temporaryPath, JSON.stringify(students, null, 2), 'utf8');
    await fs.rename(temporaryPath, dataPath);
}

function runMutation(operation) {
    const result = mutationQueue.then(operation, operation);
    mutationQueue = result.then(() => undefined, () => undefined);
    return result;
}

async function getAll() {
    await mutationQueue;
    return readFromDisk();
}

async function getById(id) {
    await mutationQueue;
    const students = await readFromDisk();
    return students.find((student) => student.id === id) || null;
}

function create(student) {
    return runMutation(async () => {
        const students = await readFromDisk();
        students.push(student);
        await saveToDisk(students);
        return student;
    });
}

function replaceById(id, updatedFields) {
    return runMutation(async () => {
        const students = await readFromDisk();
        const index = students.findIndex((student) => student.id === id);
        if (index === -1) {
            return null;
        }

        students[index] = {
            ...students[index],
            ...updatedFields,
            id,
            updatedAt: new Date().toISOString()
        };
        await saveToDisk(students);
        return students[index];
    });
}

function removeById(id) {
    return runMutation(async () => {
        const students = await readFromDisk();
        const index = students.findIndex((student) => student.id === id);
        if (index === -1) {
            return null;
        }

        const [removedStudent] = students.splice(index, 1);
        await saveToDisk(students);
        return removedStudent;
    });
}

module.exports = { getAll, getById, create, replaceById, removeById };