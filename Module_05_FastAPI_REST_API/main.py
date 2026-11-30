from fastapi import FastAPI, HTTPException, Depends
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from pydantic import BaseModel, Field
from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import declarative_base, sessionmaker, Session
import secrets

DATABASE_URL="sqlite:///./items.db"
engine=create_engine(DATABASE_URL,connect_args={"check_same_thread":False})
SessionLocal=sessionmaker(bind=engine,autoflush=False,autocommit=False)
Base=declarative_base()
security=HTTPBasic()

# Demo credentials for training only. Replace with secure auth for real apps.
DEMO_USER="admin"
DEMO_PASSWORD="change-me"

class Item(Base):
    __tablename__="items"
    id=Column(Integer,primary_key=True,index=True)
    name=Column(String(100),nullable=False)
    description=Column(String(500),default="")
    price=Column(Float,nullable=False)

Base.metadata.create_all(bind=engine)

class ItemIn(BaseModel):
    name:str=Field(min_length=1,max_length=100)
    description:str=Field(default="",max_length=500)
    price:float=Field(ge=0)

class ItemOut(ItemIn):
    id:int
    class Config: from_attributes=True

app=FastAPI(title="Module 05 Item REST API",version="1.0")
def get_db():
    db=SessionLocal()
    try: yield db
    finally: db.close()

def auth(credentials:HTTPBasicCredentials=Depends(security)):
    u=secrets.compare_digest(credentials.username,DEMO_USER)
    p=secrets.compare_digest(credentials.password,DEMO_PASSWORD)
    if not (u and p): raise HTTPException(status_code=401,detail="Invalid credentials",headers={"WWW-Authenticate":"Basic"})
    return credentials.username

@app.get("/")
def root(): return {"message":"API is running","docs":"/docs"}
@app.get("/items",response_model=list[ItemOut],dependencies=[Depends(auth)])
def list_items(db:Session=Depends(get_db)): return db.query(Item).all()
@app.get("/items/{item_id}",response_model=ItemOut,dependencies=[Depends(auth)])
def get_item(item_id:int,db:Session=Depends(get_db)):
    item=db.get(Item,item_id)
    if not item: raise HTTPException(404,"Item not found")
    return item
@app.post("/items",response_model=ItemOut,status_code=201,dependencies=[Depends(auth)])
def create_item(data:ItemIn,db:Session=Depends(get_db)):
    item=Item(**data.model_dump()); db.add(item); db.commit(); db.refresh(item); return item
@app.put("/items/{item_id}",response_model=ItemOut,dependencies=[Depends(auth)])
def update_item(item_id:int,data:ItemIn,db:Session=Depends(get_db)):
    item=db.get(Item,item_id)
    if not item: raise HTTPException(404,"Item not found")
    for key,value in data.model_dump().items(): setattr(item,key,value)
    db.commit(); db.refresh(item); return item
@app.delete("/items/{item_id}",status_code=204,dependencies=[Depends(auth)])
def delete_item(item_id:int,db:Session=Depends(get_db)):
    item=db.get(Item,item_id)
    if not item: raise HTTPException(404,"Item not found")
    db.delete(item); db.commit()
