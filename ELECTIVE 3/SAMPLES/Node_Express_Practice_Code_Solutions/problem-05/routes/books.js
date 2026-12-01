const express = require('express');
const booksController = require('../controllers/booksController');

const router = express.Router();

router.get('/', booksController.listBooks);
router.post('/', booksController.createBook);
router.get('/:id', booksController.getBook);
router.put('/:id', booksController.replaceBook);
router.delete('/:id', booksController.deleteBook);

module.exports = router;