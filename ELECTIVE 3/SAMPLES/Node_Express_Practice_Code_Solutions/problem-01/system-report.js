const fs = require('node:fs/promises');
const path = require('node:path');
const os = require('node:os');

const reportDirectory = path.join(__dirname, 'reports');
const reportPath = path.join(reportDirectory, 'system-report.json');
const reportLabel = process.argv.slice(2).join(' ').trim() || 'General System Report';

async function main() {
    const report = {
        label: reportLabel,
        generatedAt: new Date().toISOString(),
        hostName: os.hostname(),
        operatingSystem: os.platform(),
        osRelease: os.release(),
        architecture: os.arch(),
        nodeVersion: process.version,
        processId: process.pid,
        currentWorkingDirectory: process.cwd(),
        scriptDirectory: __dirname,
        uptimeSeconds: Math.floor(os.uptime()),
        cpuCount: os.cpus().length,
        totalMemoryMB: Math.round(os.totalmem() / (1024 * 1024)),
        freeMemoryMB: Math.round(os.freemem() / (1024 * 1024))
    };

    try {
        await fs.mkdir(reportDirectory, { recursive: true });
        await fs.writeFile(reportPath, JSON.stringify(report, null, 2), 'utf8');

        const savedText = await fs.readFile(reportPath, 'utf8');
        const savedReport = JSON.parse(savedText);

        console.log('System report saved successfully.');
        console.log(`Label: ${savedReport.label}`);
        console.log(`Host: ${savedReport.hostName}`);
        console.log(`Operating system: ${savedReport.operatingSystem}`);
        console.log(`CPU cores/logical processors reported: ${savedReport.cpuCount}`);
        console.log(`File: ${reportPath}`);
    } catch (error) {
        console.error('Unable to create the system report:', error.message);
        process.exitCode = 1;
    }
}

main();