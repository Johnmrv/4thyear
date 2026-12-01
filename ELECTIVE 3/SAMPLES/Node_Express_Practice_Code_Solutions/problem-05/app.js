const express = require('express');
const bookRoutes = require('./routes/books');

const app = express();
const port = Number(process.env.PORT) || 3000;

app.use(express.json());
app.use('/api/books', bookRoutes);

app.use((req, res) => {
    res.status(404).json({ error: 'Route not found.' });
});

app.listen(port, () => {
    console.log(`Books API listening at http://localhost:${port}`);
});