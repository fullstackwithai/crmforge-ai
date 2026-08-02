from pathlib import Path
from fastapi import Depends, FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from sqlalchemy import func
from sqlalchemy.orm import Session
from pydantic import BaseModel, EmailStr
from app.core.database import Base,engine,get_db,SessionLocal
from app.core.models import Lead,Deal,Task,Note
from app.services.ai import score_lead,draft_email
app=FastAPI(title="CRMForge AI",version="1.0.0")
Base.metadata.create_all(bind=engine)
def seed():
    db=SessionLocal()
    try:
        if db.query(Lead).count()==0:
            db.add_all([
                Lead(name="Maya Chen",company="Northstar Labs",email="maya@example.com",source="referral",employees=240,budget=18000,engagement=9,status="qualified"),
                Lead(name="Daniel Reed",company="Harbor Retail",email="daniel@example.com",source="website",employees=45,budget=6000,engagement=5,status="new")
            ])
            db.add(Deal(title="Northstar AI rollout",value=42000,stage="proposal",probability=70))
            db.add(Task(title="Prepare Northstar proposal",owner="Arsim Shefkiu"))
            db.commit()
    finally: db.close()
seed()
app.mount("/static",StaticFiles(directory=Path(__file__).parent/"static"),name="static")
@app.get("/")
def home(): return FileResponse(Path(__file__).parent/"static"/"index.html")
@app.get("/api/health")
def health(): return {"status":"ok","service":"CRMForge AI"}
@app.get("/api/dashboard")
def dashboard(db:Session=Depends(get_db)):
    pipeline=db.query(func.sum(Deal.value)).scalar() or 0
    return {"leads":db.query(Lead).count(),"deals":db.query(Deal).count(),"pipeline_value":pipeline,"open_tasks":db.query(Task).filter(Task.status=="open").count()}
class LeadCreate(BaseModel):
    name:str; company:str; email:EmailStr; source:str="website"; employees:int=1; budget:float=0; engagement:int=0
class EmailDraft(BaseModel):
    name:str; company:str; goal:str
@app.get("/api/leads")
def leads(db:Session=Depends(get_db)):
    rows=db.query(Lead).order_by(Lead.id.desc()).all()
    return [{**{"id":r.id,"name":r.name,"company":r.company,"email":r.email,"status":r.status},**score_lead(r.employees,r.budget,r.engagement)} for r in rows]
@app.post("/api/leads")
def create_lead(payload:LeadCreate,db:Session=Depends(get_db)):
    row=Lead(**payload.model_dump()); db.add(row); db.commit(); db.refresh(row)
    return {"id":row.id,**score_lead(row.employees,row.budget,row.engagement)}
@app.post("/api/ai/draft-email")
def email(payload:EmailDraft):
    return {"draft":draft_email(payload.name,payload.company,payload.goal)}
@app.get("/api/deals")
def deals(db:Session=Depends(get_db)):
    return [{"id":r.id,"title":r.title,"value":r.value,"stage":r.stage,"probability":r.probability} for r in db.query(Deal).all()]
