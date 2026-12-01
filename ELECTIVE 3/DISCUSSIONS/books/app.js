const express = require('express');
const mongoose = require('mongoose');
const booksRouter = require('./routes/books');

const app = express();

app.use(express.json());
app.use('/books', booksRouter);

mongoose.connect(process.env.MONGODB_URI || 'mongodb://127.0.0.1:27017/books')
    .then(() => console.log('Connected to MongoDB'))
    .catch((err) => console.error('MongoDB connection error:', err.message));

const PORT = process.env.PORT || 3000;

app.listen(PORT, () => {
    console.log(`Books API running at http://localhost:${PORT}`);
});