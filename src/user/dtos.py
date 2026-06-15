from pydantic import BaseModel

class UserSchena(BaseModel):
    name : str
    username : str
    password : str
    email : str

class UserResponseSchena(BaseModel):
    name : str
    username : str
    email : str
    id : int


class LoginSchena(BaseModel):
    username : str
    password : str
