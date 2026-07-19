
from pydantic import BaseModel,EmailStr,conint
from datetime import datetime


class PostBase(BaseModel):
    title: str
    content: str
    published: bool = True

class ResponseUser(BaseModel):
    email : EmailStr
    user_id : int
    created_at : datetime
    class Config:
        orm_mode = True

class PostCreate(PostBase):
    pass

class ResponsePost(PostBase):
    id : int
    created_at : datetime
    owner_id : int
    owner : ResponseUser
    class Config:
        orm_mode = True

class PostOut(BaseModel):
    Post : ResponsePost
    vote : int 
    class Config:
        orm_mode = True

class UserCreate(BaseModel):
    email: EmailStr
    password: str



class UserLogin(BaseModel):
    email: EmailStr
    password: str

class Token(BaseModel):
    access_token : str
    token_type : str

class Vote(BaseModel):
    post_id : int
    dir : conint(le=1)