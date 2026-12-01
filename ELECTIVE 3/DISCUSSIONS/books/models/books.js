const mongoose = require('mongoose');

const bookSchema = new mongoose.Schema({
    title: { type: String, required: true },
    author: { type: String, required: true },
    year: { type: Number, min: 1450 },
    isbn: { type: String, required: true, unique: true },
}, {timestamps: true});

module.exports = mongoose.model('Book', bookSchema);