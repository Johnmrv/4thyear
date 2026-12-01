const express = require('express');
const http = require('http');
const path = require('path');
const os = require('os');
const cors = require('cors');
const morgan = require('morgan');
const chalk = require('chalk');

const studentRoutes = require('./routes/studentRoutes');
const pageRoutes = require('./routes/pageRoutes');

const app = express();
const PORT = 3000;

app.set('view engine', 'ejs');
app.set('views', path.join(__dirname, 'views'));

app.use(express.json());
app.use(express.urlencoded({ extended: true }));
app.use(cors());
app.use(morgan('dev'));
app.use(express.static(path.join(__dirname, 'public')));

app.use((req, res, next) => {
    req.requestTime = new Date().toLocaleString();
    next();
});

app.get('/health', (req, res) => {
    res.status(200).send('Student Management API is running.');
});

app.get('/api/system', (req, res) => {
    res.status(200).json({
        platform: os.platform(),
        architecture: os.arch(),
        cpuCount: os.cpus().length,
        totalMemoryMB: Math.round(os.totalmem() / 1024 / 1024),
        freeMemoryMB: Math.round(os.freemem() / 1024 / 1024),
        nodeVersion: process.version,
        processId: process.pid
    });
});

app.use('/api/students', studentRoutes);
app.use('/', pageRoutes);

app.use((req, res) => {
    res.status(404).json({ error: 'Route not found.' });
});

app.use((err, req, res, next) => {
    if (res.headersSent) return next(err);

    console.error(chalk.red(`Request error: ${err.message}`));
    const statusCode = err.status || 500;
    res.status(statusCode).json({
        error: statusCode === 400 ? 'Invalid request.' : 'Internal server error.'
    });
});

const server = http.createServer(app);

server.on('error', (err) => {
    console.error(chalk.red(`Server error: ${err.message}`));
});

server.listen(PORT, () => {
    console.log(chalk.green(`Student Management app is running at http://localhost:${PORT}`));
    console.log(chalk.cyan(`Process ID: ${process.pid} | Platform: ${os.platform()}`));
});
