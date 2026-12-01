const Book = require('../models/books');

module.exports.createBook = async (req, res) => {
    try {
        const book = new Book({
            title: 'The Hobbit',
            author: 'J.R.R. Tolkien',
            year: 1937,
            isbn: '9780547928227'
        });
        await book.save();
        res.send('Book created successfully');
    } catch (err) {
        console.log(err.message);
        res.status(500).send(err.message);
    }
};

module.exports.getAllBooks = async (req, res) => {
    try {
        res.json(await Book.find());
    } catch (err) {
        res.status(500).send(err.message);
    }
};

module.exports.getBookById = async (req, res) => {
    try {
        const book = await Book.findById(req.params.id);
        if (!book) return res.status(404).send('Book not found');
        res.json(book);
    } catch (err) {
        res.status(500).send(err.message);
    }
};