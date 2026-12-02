from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import random
from datetime import date, datetime, timedelta

app = FastAPI()

class Course(BaseModel):
  name: str
  code: str
  semester: str
  id: int

class CourseCreate(BaseModel):
  name:str
  code:str
  semester:str


class Deadline(BaseModel):
  deadline_id: int
  course_id: int
  title: str
  type: str
  due_date: date
  completed: bool

class DeadlineCreate(BaseModel):
  title:str
  type:str
  due_date: date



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
  return list(courses.values());


@app.post("/courses", status_code=201)
def createCourse(course_in: CourseCreate):
 #newCourse = Course(name=courseName, code=courseCode, semester=courseSemester, courseId=id);
  newId = random.randint(1,1000);
  while newId in courses.keys():
    newId = random.randint(1,1000);

  icourseId = random.randint(1,10000);
  present = True
  while present:
    present = False
    for value in courses.values():
      if icourseId == value.id:
        present = True
    if (present):
      icourseId = random.randint(1,10000)    

  
  newCourse = Course(
    name=course_in.name, 
    code=course_in.code, 
    semester=course_in.semester, 
    id = icourseId)
  
  courses[newId] = newCourse
  return newCourse


@app.get("/courses/{courseId}")
def getCourse(courseId:int):
  x = courseId
  returnCourse = None
  for value in courses.values():
    if x == value.id:
      returnCourse = value

  if returnCourse == None:
    raise HTTPException(status_code=404, detail="Course not found")
  return returnCourse

@app.put("/courses/{courseId}")
def updateCourse(courseId:int, course_in:CourseCreate):
  x = courseId
  found = False

  for value in courses.values():
    if x == value.id :
      found = True
      targetCourse = value
      break

  if not found:
    raise HTTPException(status_code=404, detail="Course not found")

  targetCourse.name = course_in.name
  targetCourse.code = course_in.code
  targetCourse.semester = course_in.semester

  return targetCourse
  
@app.delete("/courses/{courseId}", status_code=204)
def deleteCourse(courseId:int):
  x = courseId
  found = False
  for value in courses.values():
    if x == value.id:
      found = True
      targetCourse = value
      break

  if not found:
    raise HTTPException(status_code=404, detail="Course not found")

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

@app.post("/courses/{icourse_id}/deadlines", stauts_code = 201)
def createDeadline(icourse_id:int, deadline_in: DeadlineCreate):

  #todo: you should change the ideadline_id to random generation and comparing it to deadline id's to make sure it is unique( haven't done that yet, so check it out when updatingnow )
  
    

    ideadline_Id = random.randint(1,10000)
    present = True
    while present:
      present = False
      for value in deadlines.values():
        if ideadline_Id == value.deadline_id:
          present = True
      if (present):
        ideadline_Id = random.randint(1,10000) 
        
    x = icourse_id
    found = False
    for value in courses.values():
      if x == value.id:
        found = True
        break
    if not found:
      raise HTTPException(status_code=404, detail="Course not found")
    dictId = random.randint(1,20000)
    while dictId in deadlines.keys():
      dictId = random.randint(1,20000)

    newDeadline = Deadline(
      deadline_id=ideadline_Id, 
      course_id=icourse_id, 
      title=deadline_in.title, 
      type = deadline_in.type,
      due_date = deadline_in.due_date,
      completed = False)
    
    deadlines[dictId] = newDeadline

    return newDeadline



@app.delete("/deadlines/{deadline_id}", status_code = 204)
def deleteDeadline(deadline_id:int):
  x = deadline_id
  found = False
  for value in deadlines.values():
    if x == value.deadline_id:
      found = True
      targetDeadline = value
      break
  if not found:
    raise HTTPException(status_code=404, detail="Deadline not found")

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
    raise HTTPException(status_code=404, detail="Deadline not found")

  targetDeadline.completed = icompleted

  return targetDeadline

# to do : GET /deadlines/upcoming?days=7

@app.get("/deadlines/upcoming")
def get_upcoming(days: int = 7):
# 1. figure out today's date
  today = date.today()
  print(today)
# 2. figure out the cutoff date (today + days)
  future_date = date.today() + timedelta(days=days)
# 3. go through every deadline
  upcomingDeadlines = []
  for deadlineVal in deadlines.values():
    # 4. keep it if: due between today and cutoff, AND not completed
    if deadlineVal.due_date <= future_date and deadlineVal.due_date >= today and  deadlineVal.completed==False:
      upcomingDeadlines.append(deadlineVal)
      # 5. sort the kept ones by due_date
  upcomingDeadlines.sort(key=lambda x:x.due_date)
  return upcomingDeadlines


# 6. return them