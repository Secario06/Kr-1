from fastapi import FastAPI
from fastapi.responses import FileResponse
from models import User, Feedback

app = FastAPI()

user = User(name="Андрей Манукян", id=1)

feedbacks = []


@app.get("/")
async def root():
    return {"message": "Автоперезагрузка действительно работает"}


@app.get("/html")
async def get_html():
    return FileResponse("index.html")


@app.get("/users")
async def get_user():
    return user

@app.post("/feedback")
async def create_feedback(feedback: Feedback):

    feedbacks.append(feedback)

    return {
        "message": f"Feedback received. Thank you, {feedback.name}."
    }

@app.get("/feedbacks")
async def get_all_feedbacks():

    return {"feedbacks": feedbacks}