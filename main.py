from fastapi import FastAPI,Path,HTTPException,Query
from fastapi.responses import JSONResponse
from pydantic import BaseModel,Field,computed_field
from typing import Annotated,Literal,Optional
import json

app=FastAPI()

class Courses(BaseModel):
    id:Annotated[str,Field(...,description='Id of course',examples=['C001'])]
    course_name:Annotated[str,Field(...,description='name of course')]
    category:Annotated[str,Field(...,description='category of course')]
    level:Annotated[Literal['Beginner','Intermediate','Advance'],Field(...,description='level of course')]
    duration:Annotated[int,Field(...,description='duration of course')]
    price:Annotated[int,Field(...,description='price of course')]
    rating:Annotated[float,Field(...,gt=0,description='rating of course')]
    skills:Annotated[list[str],Field(...,description='skills for course')]

def load_data():
    with open('courses.json','r') as f:
        data=json.load(f)
    return data
def save_data(data):
    with open('courses.json','w')as f:
        json.dump(data,f)

@app.get("/")
def hello():
    return {'message':'Course Recommender System'}

@app.get("/about")
def about():
    return {'message':'a fully functional API to recommed courses'}

@app.get('/view')
def view():
    data=load_data()
    return data

@app.get('/course/{id}')
def view_patient(patient_id:str=Path(...,description='id of course in db',example='C001')):
    data=load_data()

    if id in data:
        return data[id]
    raise HTTPException(status_code=404,detail='course not found')

@app.post('/create')
def create_course(course:Courses):
    data=load_data()
    if course.id in data:
        raise HTTPException(status_code=400,detail='Course already exists')
    data[course.id]=course.model_dump(exclude=['id'])
    save_data(data)
    return JSONResponse(status_code=201,content={'message':'course created successfully'})

@app.delete('/delete/{id}')
def delete_course(id:str):
    data=load_data()
    if id not in data:
        raise HTTPException(status_code=404,detail='course not found')
    del data[id]
    save_data(data)
    return JSONResponse(status_code=200,content={'message':'course deleted successfully'})
