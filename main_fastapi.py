from fastapi import FastAPI
from pydantic import BaseModel
from veterinario import router as veterinario_router

app = FastAPI()

# Incluir el router de veterinario
app.include_router(veterinario_router)

class User(BaseModel):
    id: str
    email: str
    age: int
    is_admin: bool

@app.get("/")
async def root():
    return {"message": "Hello World - FastAPI con Veterinarios"}

@app.get("/users")
async def get_users(id):
    return {"id": id}

@app.get("/users2/{cat}")
async def get_users2(id: int, cat: str):
    return {"id": id, "cat": cat}

@app.post("/users3/{cat}")
async def get_users3(id: int, cat: str, body: dict, my_list: list):
    return {"id": id, "cat": cat, "body": body}

@app.post("/users4")
async def get_users4(user: User):
    user.age += 10
    user.email = user.email.upper()
    return user
