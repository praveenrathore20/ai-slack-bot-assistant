from fastapi import FastAPI

from routes import ai
from routes import slack

app = FastAPI()

@app.get("/")
def home():

    return {
        "status": "API running"
    }

app.include_router(ai.router)

app.include_router(slack.router)