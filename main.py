from fastapi import FastAPI

from database import Base, engine
import models
from routers.auth import router

Base.metadata.create_all(bind=engine)

app = FastAPI()
app.include_router(router)
@app.get("/")
def check_api():
    return{
        "message": "api chạy thành công"
    }
