from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from db.base import Base
from routes import auth, upload, video
from db.db import engine
app = FastAPI()

origins = ["http://localhost", "https://localhost:3000"]

app.add_middleware(
    CORSMiddleware,  # cross origin resource sharing
    allow_origins=origins,  # these urls can acess backend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router, prefix='/auth')
app.include_router(upload.router, prefix='/upload/video')
app.include_router(video.router, prefix = '/videos')

@app.get("/")
def root():
    return "Hello wrld !!!"

Base.metadata.create_all(engine) #creates all db automatically