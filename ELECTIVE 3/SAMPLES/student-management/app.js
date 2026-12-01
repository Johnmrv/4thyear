const express = require("express");
const path = require("path");
const cors = require("cors");
const morgan = require("morgan");
const chalk = require("chalk");

const app = express();
const PORT = 3000;

const studentRoutes = require("./routes/studentRoutes");
const fs = require("fs");

app.use(cors());
app.use(express.json());
app.use(express.urlencoded({ extended: true }));
app.use(morgan("dev"));

app.set("view engine", "ejs");
app.set("views", path.join(__dirname, "views"));

app.get("/", (req, res) => {
    res.send("Welcome to Student Management API");
});

app.get("/students", (req, res) => {
    const filePath = path.join(__dirname, "data", "students.json");
    const students = JSON.parse(fs.readFileSync(filePath, "utf8"));

    res.render("students", { students: students });
});

app.use("/api/students", studentRoutes);

app.use((req, res) => {
    res.status(404).json({
        message: "Route not found"
    });
});

app.listen(PORT, () => {
    console.log(chalk.green(`Server running at http://localhost:${PORT}`));
});