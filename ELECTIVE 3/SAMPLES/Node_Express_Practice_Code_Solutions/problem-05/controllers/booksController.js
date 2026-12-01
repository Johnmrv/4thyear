let books = [
    { id: 1, title: 'Node.js Basics', author: 'A. Santos' },
    { id: 2, title: 'Learning Express', author: 'M. Reyes' }
];
let nextId = 3;

function findBookId(rawId) {
    const id = Number(rawId);
    return Number.isInteger(id) && id > 0 ? id : null;
}

function listBooks(req, res) {
    res.status(200).json(books);
}

function getBook(req, res) {
    const id = findBookId(req.params.id);
    if (id === null) {
        return res.status(400).json({ error: 'Book ID must be a positive integer.' });
    }

    const book = books.find((item) => item.id === id);
    if (!book) {
        return res.status(404).json({ error: 'Book not found.' });
    }

    return res.status(200).json(book);
}

function createBook(req, res) {
    const title = typeof req.body.title === 'string' ? req.body.title.trim() : '';
    const author = typeof req.body.author === 'string' ? req.body.author.trim() : '';

    if (!title || !author) {
        return res.status(400).json({ error: 'Title and author are required.' });
    }

    const book = { id: nextId++, title, author };
    books.push(book);
    return res.status(201).json(book);
}

function replaceBook(req, res) {
    const id = findBookId(req.params.id);
    if (id === null) {
        return res.status(400).json({ error: 'Book ID must be a positive integer.' });
    }

    const title = typeof req.body.title === 'string' ? req.body.title.trim() : '';
    const author = typeof req.body.author === 'string' ? req.body.author.trim() : '';
    if (!title || !author) {
        return res.status(400).json({ error: 'PUT requires both title and author.' });
    }

    const index = books.findIndex((item) => item.id === id);
    if (index === -1) {
        return res.status(404).json({ error: 'Book not found.' });
    }

    books[index] = { id, title, author };
    return res.status(200).json(books[index]);
}

function deleteBook(req, res) {
    const id = findBookId(req.params.id);
    if (id === null) {
        return res.status(400).json({ error: 'Book ID must be a positive integer.' });
    }

    const index = books.findIndex((item) => item.id === id);
    if (index === -1) {
        return res.status(404).json({ error: 'Book not found.' });
    }

    const deletedBook = books[index];
    books.splice(index, 1);
    return res.status(200).json({ message: 'Book deleted.', book: deletedBook });
}

module.exports = {
    listBooks,
    getBook,
    createBook,
    replaceBook,
    deleteBook
};