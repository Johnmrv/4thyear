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
