from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import psycopg2
from psycopg2.extras import RealDictCursor
import time
from app.utils import hash_password
from . import models
from .database import  engine, get_db
from .routers import posts, users,authentication,votes


models.Base.metadata.create_all(bind=engine)

app = FastAPI()

origins = ['*']

app.add_middleware(
    CORSMiddleware,
    allow_origins = origins,
    allow_credentials = True,
    allow_methods = ["*"],
    allow_headers = ["*"],
)



while True:
    try:
        conn = psycopg2.connect(host='localhost' ,database='Python FastAPI' ,user='postgres'
                                , password='pitty2006', cursor_factory=RealDictCursor)
        cursor=conn.cursor()
        print("Database connection was successful")
        break
    except Exception as error:
        print("Connecting to database failed")
        print("Error: ", error)
        time.sleep(2)



@app.get("/")
def root():
    return {"message": "Hello DUDE"}


app.include_router(posts.router)
app.include_router(users.router)
app.include_router(authentication.router)
app.include_router(votes.router)

 


