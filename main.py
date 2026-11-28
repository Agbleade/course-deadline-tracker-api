from fastapi import FastAPI
from pydantic import BaseModel
import random
from datetime import date

app = FastAPI()

class Course(BaseModel):
  name: str
  code: str
  semester: str
  id: int

class Deadline(BaseModel):
  deadline_id: int
  course_id: int
  title: str
  type: str
  due_date: date
  completed: bool



courses: dict[int, Course] = {
  1: Course(name="Operating Systems", code="CS 324", semester="Fall 2026", id=2839),
  2: Course(name="Software Engineering", code = "CS 332", semester="Spring 2027", id=2893),
  3: Course(name="Computer Ethics", code="CS 333", semester = "Spring 2027", id=9283),
  4: Course(name="Statistics", code = "MATH 329", semester ="Fall 2026", id=2283),
  5: Course(name="Gloabl health", code = "HONS 330", semester = "Fall 2027", id = 3822)
}

deadlines: dict[int, Deadline] = {
  1: Deadline(deadline_id= 1010, course_id= 2839, title = "HW 4", type = "Assignment", due_date= date(2026, 11, 30), completed=False),
  2: Deadline(deadline_id= 1011, course_id= 2893, title = "Quiz 5", type = "Quiz", due_date= date(2026, 12, 5), completed = False),
  3: Deadline(deadline_id=1012, course_id = 9283, title= "Midexam 1", type="Midterm", due_date = date(2026, 12,13), completed = False),
  4: Deadline(deadline_id= 1013, course_id= 2839, title = "Quiz 6", type = "Quiz", due_date= date(2026, 12, 3), completed = False) 
}

@app.get("/courses") 
def get_all():
  return list(courses.items());


@app.post("/courses")
def createCourse(courseName:str, courseCode:str, courseSemester:str, courseId:int):
 #newCourse = Course(name=courseName, code=courseCode, semester=courseSemester, courseId=id);
  newId = random.randint(1,1000);
  while newId in courses.keys():
    newId = random.randint(1,1000);

  
  newCourse = Course(name=courseName, code=courseCode, semester=courseSemester, id = courseId)
  courses[newId] = newCourse


@app.get("/courses/{courseId}")
def getCourse(courseId:int):
  x = courseId
  
  for value in courses.values():
    if x == value.id:
      returnCourse = value

  return returnCourse

@app.put("/courses/{courseId}")
def updateCourse(courseId:int, newName:str, newCode:str, newSemester:str):
  x = courseId
  found = False

  for value in courses.values():
    if x == value.id :
      found = True
      targetCourse = value
      break

  if not found:
    raise KeyError(f"Course id {courseId} not found")

  targetCourse.name = newName
  targetCourse.code = newCode
  targetCourse.semester = newSemester
  
@app.delete("/courses/{courseId}")
def deleteCourse(courseId:int):
  x = courseId
  found = False
  for value in courses.values():
    if x == value.id:
      found = True
      targetCourse = value
      break

  if not found:
    raise ValueError(f"Course not found")

  for key, value in courses.items():
    if (value == targetCourse):
      del courses[key]
      break

    
@app.get("/courses/{course_id}/deadlines")
def getAllDeadlines(course_id:int):
  course_deadlines = []
  for value in deadlines.values():
    if course_id == value.course_id:
      course_deadlines.append(value)

  return course_deadlines

@app.post("/courses/{course_id}/deadlines")
def createDeadline(ideadline_id: int, icourse_id:int, ititle:str, itype:str, idue_date:date, icompleted:bool):

  #todo: you should change the ideadline_id to random generation and comparing it to deadline id's to make sure it is unique( haven't done that yet, so check it out when updatingnow )
  x = icourse_id
  found = False
  for value in courses.values():
    if x == value.id:
      found = True
      break
  if not found:
    raise ValueError(f"Course not found")
  dictId = random.randint(1,20000)
  while dictId in deadlines.keys():
    dictId = random.randint(1,20000)

  newDeadline = Deadline(deadline_id=ideadline_id, course_id=icourse_id, title=ititle, type = itype, due_date = idue_date, completed = icompleted)
  deadlines[dictId] = newDeadline


# to do : GET /deadlines/upcoming?days=7


@app.delete("/deadlines/{deadline_id}")
def deleteDeadline(deadline_id:int):
  x = deadline_id
  found = False
  for value in deadlines.values():
    if x == value.deadline_id:
      found = True
      targetDeadline = value
      break
  if not found:
    raise ValueError(f"Deadline not found")

  for key, value in deadlines.items():
    if (value == targetDeadline):
      del deadlines[key]
      break
  

@app.patch("/deadlines/{deadline_id}")
def updateDeadline(deadline_id:int, icompleted:bool):
  x = deadline_id
  found = False
  for value in deadlines.values():
    if x == value.deadline_id:
      found = True
      targetDeadline = value
      break
  if not found:
    raise ValueError(f"Deadline not found")

  targetDeadline.completed = icompleted
