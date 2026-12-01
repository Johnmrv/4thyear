// import model
const Student = require('../models/students');

module.exports.createStudent = async (req, res)=>{
  try{

    const student = new Student({
      studentNumber: 'S12347',
      firstName: 'Juan',
      lastName: 'Dela Cruz',
      age: 20,
      course: 'Computer Science',
      email: 'juan.delacruz@example.com'
    });

    await student.save();
    res.send('Student created successfully');
  }
    catch(err){
      console.log(err.message);
      res.status(500).send(err.message);
    }
  
}

module.exports.getAllStudents = async (req, res)=>{
  try{
    const students = await Student.find();
    res.json(students);
  }
  catch(err){
    console.log(err.message);
    res.status(500).send(err.message);
  }
}
// localhost:3000/students/:id
module.exports.getStudentById = async (req, res)=>{
  try{
    const student = await Student.findById(req.params.id);
    if(!student){
      return res.status(404).send('Student not found');
    }
    res.json(student);
  }
  catch(err){
    console.log(err.message);
    res.status(500).send(err.message);
  }
}