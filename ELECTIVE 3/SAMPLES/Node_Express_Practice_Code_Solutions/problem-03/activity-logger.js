const { EventEmitter } = require('node:events');
const fs = require('node:fs/promises');
const path = require('node:path');
const os = require('node:os');
const { v4: uuidv4 } = require('uuid');
const chalk = require('chalk');

const activityBus = new EventEmitter();
const logDirectory = path.join(__dirname, 'logs');
const logPath = path.join(logDirectory, 'activity.log');
let writeQueue = Promise.resolve();

activityBus.on('activity', (activity) => {
    writeQueue = writeQueue
        .then(async () => {
            await fs.mkdir(logDirectory, { recursive: true });
            await fs.appendFile(logPath, `${JSON.stringify(activity)}\n`, 'utf8');
            console.log(chalk.green(`Logged: ${activity.action} (${activity.id})`));
        })
        .catch((error) => {
            console.error(chalk.red(`Could not write activity log: ${error.message}`));
        });
});

function recordActivity(action, details = {}) {
    activityBus.emit('activity', {
        id: uuidv4(),
        action,
        details,
        timestamp: new Date().toISOString(),
        hostName: os.hostname()
    });
}

async function main() {
    recordActivity('APP_STARTED', { mode: 'demo' });
    recordActivity('STUDENT_ADDED', { studentName: 'Ana Santos' });
    recordActivity('STUDENT_DELETED', { studentId: 'example-id' });

    await writeQueue;
    console.log(`Activity log location: ${logPath}`);
}

main().catch((error) => {
    console.error(chalk.red(error.message));
    process.exitCode = 1;
});