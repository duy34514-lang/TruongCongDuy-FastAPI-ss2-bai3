from fastapi import FastAPI

app = FastAPI()
students = [
    {"id": 1, "name": "An", "status": "inactive"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "inactive"},
    {"id": 4, "name": "Dung", "status": "pending"}
]

@app.get("/students/active")
def get_students_active():
    students_active = []
    for item in students:
        if item['status'] == 'active':
            students_active.append(item)
    if not students_active :
        return {
                "message": "Không có sinh viên đang học",
                "data": []
                }
    return students_active