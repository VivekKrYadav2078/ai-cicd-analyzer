from fastapi import FastAPI, Request, Depends
from pydantic import BaseModel
from app.routers.github import router as github_router
from app.models.user import User
from app.models.repository import Repository
from app.models.workflow_run import WorkflowRun
from app.core.database import Base,engine,get_db
app=FastAPI()
Base.metadata.create_all(bind=engine)
app.include_router(github_router)

class UserTest(BaseModel):
    name:str
    email:str
    github_user_id:str



@app.get("/")
def root():
    return {
        "message":"AI CI/CD Analyzer"
    }

@app.post("/test")
def test(usertest:UserTest, db=Depends(get_db)):
   
    user=User(name=usertest.name,
              email=usertest.email,
              github_user_id=usertest.github_user_id)
    
    db.add(user)
    db.commit()
    return{
        "message":"user created success"
    }
# async def test(request:Request,
#         db=Depends(get_db)):
#     data=await request.json()
#     print(data)
#     return{
#         "message":"Url hit succeess"
#     }

@app.get("/users")
def get_user(db=Depends(get_db)):
    users=db.query(User).all()
    return users

