from fastapi import FastAPI, HTTPException
from pydantic import  BaseModel
app = FastAPI()


students = [
    {"name": "y", "age": 26, "id": 1},
    {"name": "yos", "age": 6, "id": 2},
    {"name": "yonni", "age": 15, "id": 3},
    {"name": "yon", "age": 26, "id": 4}
]



class Student(BaseModel):
    name: str
    age:int
    city:str





@app.get("/students/{student_id}")
def get_student(student_id: int):
    for student in students:
        if student["id"] == student_id:
            return student
    raise HTTPException(status_code=404, detail="Student not found")

# יחזיר שגיאה מכיוון שהוא מוגדר לint


@app.get("/students")
def students_by_city(city=None):
    if city is None:
        return students
    return [student for student in students if student["city"] == city]


@app.post("/students", status_code=201)
def add_student(student: Student):
    if Student.age <= 16:
        raise HTTPException(status_code=404, detail="low age")
    new_student = {"id": len(students) + 1, "name": student.name,
                       "age": student.age, "city": student.city}
    students.append(new_student)
    return new_student


# 422 כשהמבנה או הטיפוס שגויים
# 400 לא עומד בכלל העסקי
# 422
# 400
# 422


@app.get("/students/stats")
def get_details():
    total = 0
    for student in students:
        total += student["age"]
    return {"count": len(students) , "avg" : round(total/len(students), 1)}