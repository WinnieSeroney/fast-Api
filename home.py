from fastapi import FastAPI, Path

app = FastAPI()

students= {
    "name": "Winnie",
    "age": 19,
    "class": "year 2",
    "student_id":1


}

@app.get("/")
def index():
    return{"name":"Winnie"}

@app.get("/get-student/{student_id}")
def get_student(student_id:int=Path(..., description="The ID of the student you want to view", gt=0)):

    return students[student_id]

# @app.get("/get-student/{name}")
# def get_student(name: str):
#     for student_id in students: 
#         if students[student_id]["name"] ==name:
#             return students[student_id]
#         return{"student not found"}

