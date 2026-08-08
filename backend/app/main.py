from fastapi import FastAPI

from .api import router

app = FastAPI(
    title="Map Lead Extractor",
    version="1.0"
)

app.include_router(router)


@app.get("/")
def home():

    return {
        "status": "running"
    }