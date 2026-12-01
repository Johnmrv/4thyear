const express = require('express');
const cors = require('cors');
const morgan = require('morgan');
const chalk = require('chalk');
const studentRoutes = require('./routes/students');

const app = express();
const port = Number(process.env.PORT) || 3000;

app.use(cors());
app.use(morgan('dev'));
app.use(express.json());
app.use('/api/students', studentRoutes);

app.use((req, res, next) => {
    const error = new Error(`Route not found: ${req.method} ${req.originalUrl}`);
    error.status = 404;
    next(error);
});

app.use((error, req, res, next) => {
    console.error(chalk.red(error.stack || error.message));
    const statusCode = error.status || 500;
    res.status(statusCode).json({
        error: statusCode === 500 ? 'Internal server error.' : error.message
    });
});

app.listen(port, () => {
    console.log(chalk.cyan(`Student API listening at http://localhost:${port}`));
});