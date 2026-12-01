const http = require('node:http');
const fs = require('node:fs/promises');
const path = require('node:path');

const dataPath = path.join(__dirname, 'students.json');
const port = Number(process.env.PORT) || 3000;

function sendJson(response, statusCode, data) {
    response.writeHead(statusCode, { 'Content-Type': 'application/json; charset=utf-8' });
    response.end(JSON.stringify(data));
}

const server = http.createServer(async (request, response) => {
    const requestUrl = new URL(request.url, `http://${request.headers.host || 'localhost'}`);

    if (request.method !== 'GET') {
        response.setHeader('Allow', 'GET');
        sendJson(response, 405, { error: 'Method not allowed. Use GET.' });
        return;
    }

    if (requestUrl.pathname === '/') {
        response.writeHead(200, { 'Content-Type': 'text/plain; charset=utf-8' });
        response.end('Student Directory API is running.');
        return;
    }

    if (requestUrl.pathname === '/api/students') {
        try {
            const contents = await fs.readFile(dataPath, 'utf8');
            const students = JSON.parse(contents);
            sendJson(response, 200, students);
        } catch (error) {
            console.error('Unable to load student data:', error.message);
            sendJson(response, 500, { error: 'Unable to load student data.' });
        }
        return;
    }

    sendJson(response, 404, { error: 'Endpoint not found.' });
});

server.listen(port, () => {
    console.log(`Native HTTP server listening at http://localhost:${port}`);
});