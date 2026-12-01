const express = require('express');
const cors = require('cors');
const morgan = require('morgan');
const path = require('node:path');

const app = express();
const port = Number(process.env.PORT) || 3000;

app.use(cors());
app.use(morgan('dev'));
app.use(express.json());
app.use(express.urlencoded({ extended: false }));

app.use((req, res, next) => {
    req.requestStartedAt = new Date().toISOString();
    next();
});

app.use(express.static(path.join(__dirname, 'public')));

app.get('/', (req, res) => {
    res.send('Campus Help Desk is running.');
});

app.get('/welcome', (req, res) => {
    res.send('<h1>Welcome to the Campus Help Desk</h1>');
});

app.get('/old-home', (req, res) => {
    res.redirect(302, '/welcome');
});

app.get('/api/status', (req, res) => {
    res.status(200).json({
        status: 'ok',
        requestStartedAt: req.requestStartedAt
    });
});

app.post('/api/echo', (req, res) => {
    res.status(201).json({
        message: 'Request body received.',
        received: req.body
    });
});

app.get('/api/trigger-error', (req, res) => {
    throw new Error('Demonstration error from the test endpoint.');
});

app.use((req, res, next) => {
    const error = new Error(`Endpoint not found: ${req.method} ${req.originalUrl}`);
    error.status = 404;
    next(error);
});

app.use((error, req, res, next) => {
    console.error(error.stack || error.message);
    const statusCode = error.status || 500;
    res.status(statusCode).json({
        error: statusCode === 404 ? error.message : 'Internal server error.'
    });
});

app.listen(port, () => {
    console.log(`Express server listening at http://localhost:${port}`);
});