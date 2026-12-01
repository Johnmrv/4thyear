const express = require('express');
const router = express.Router();
const books = require('../controllers/booksController');

router.get('/', books.getAllBooks);
router.get('/create', books.createBook);
router.get('/:id', books.getBookById);

module.exports = router;