from fastapi import FastAPI, HTTPException
app = FastAPI(
    title="courae API",
    description="Mini API quản lý danh sách khóa học",
    version="1.0.0"
)


courses = [
    {
        "id": 1,
        "code": "PY101",
        "name": "Python Basic",
        "level": "beginner",
        "price": 1500000
    },
    {
        "id": 2,
        "code": "FA101",
        "name": "FastAPI Basic",
        "level": "beginner",
        "price": 2000000
    }
]

@app.get("/health")
def health():
    return{"message": "API is running"}

@app.get("/courses")
def get_courses():
    return courses

@app.get("/courses/{courses_id}")
def get_courses(courses_id: int):
    if courses_id <= 0:
        raise HTTPException(status_code=400, detail="course_id must be greater than 0")
    
    for course in courses:
        if course["id"] == courses_id:
            return course

    raise HTTPException(
        status_code=404,
        detail="Course not found"
    )