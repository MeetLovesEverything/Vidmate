from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes import auth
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


@app.get("/")
def root():
    return "Hello wrld !!!"
