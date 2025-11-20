from fastapi import fastAPI,Path

app = FASTAPI(

    students ={
        name= "Winnie",
        age= 19
        class="year 2",

@app.get(/)
def Index
return("name":"Winnie")
    
@app.get("/get-student/{student_id}")
def get-student(student_id=int, Path(None,description-"The id of the student you want to view"gt=0)
                return students(student_id)
          
@app.get(/"get-student/{name}")
def get-students("name"=str)
    for students_id in students:
    


)

}