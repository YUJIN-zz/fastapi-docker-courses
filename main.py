from fastapi import FastAPI
from pydantic import BaseModel
import json
import os

app = FastAPI()

DATA_FILE = "courses.json"


class Course(BaseModel):
    name: str
    year: int
    semester: str
    grade: str


def load_courses():
    if not os.path.exists(DATA_FILE):
        return []

    with open(DATA_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def save_courses(courses):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(courses, file, ensure_ascii=False, indent=4)


@app.get("/")
def root():
    return {"message": "FastAPI Docker Courses API"}


@app.get("/courses")
def get_courses():
    return load_courses()


@app.post("/courses")
def add_course(course: Course):
    courses = load_courses()
    courses.append(course.dict())
    save_courses(courses)
    return {
        "message": "Course added successfully",
        "course": course
    }