from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from .db import Base, engine, get_db
from .models import Case, Claim, Task
from .schemas import CaseCreate, ClaimCreate, ResearchRequest
from .core import ShadowCore, AGENTS
from .dossier import dossier_payload, validate_export
Base.metadata.create_all(bind=engine)
app=FastAPI(title="SHADOW AI", version="1.0.0")
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:3000"], allow_methods=["*"], allow_headers=["*"])
@app.get("/health")
def health(): return {"status":"ok","service":"shadow-core"}
@app.get("/api/v1/dashboard")
def dashboard(db: Session=Depends(get_db)):
    return {"cases":db.query(Case).count(),"tasks":db.query(Task).count(),"waiting_approval":db.query(Task).filter_by(state="WAITING").count(),"agents":[{"name":n,"description":d,"status":"READY"} for n,d in AGENTS.items()]}
@app.get("/api/v1/cases")
def cases(db: Session=Depends(get_db)): return [{"id":c.id,"title":c.title,"country":c.country,"status":c.status,"completeness":c.completeness} for c in db.query(Case).order_by(Case.created_at.desc())]
@app.post("/api/v1/cases", status_code=201)
def create_case(body: CaseCreate, db: Session=Depends(get_db)):
    if db.query(Case).filter_by(title=body.title).first(): raise HTTPException(409,"Case already exists")
    item=Case(**body.model_dump()); db.add(item); db.commit(); db.refresh(item); return {"id":item.id, "title":item.title}
@app.post("/api/v1/cases/{case_id}/claims", status_code=201)
def add_claim(case_id:int, body:ClaimCreate, db:Session=Depends(get_db)):
    if not db.get(Case,case_id): raise HTTPException(404,"Case not found")
    claim=Claim(case_id=case_id,**body.model_dump()); db.add(claim); db.commit(); return {"id":claim.id}
@app.post("/api/v1/research", status_code=202)
def research(body:ResearchRequest, db:Session=Depends(get_db)):
    t=ShadowCore().create_research(db,body.query,body.country,body.approve_external_collection); return {"id":t.id,"state":t.state,"result":t.result}
@app.get("/api/v1/tasks")
def tasks(db:Session=Depends(get_db)): return [{"id":t.id,"type":t.type,"state":t.state,"payload":t.payload,"result":t.result} for t in db.query(Task).order_by(Task.created_at.desc())]
@app.get("/api/v1/cases/{case_id}/export/preview")
def preview(case_id:int,db:Session=Depends(get_db)):
    p=dossier_payload(db,case_id)
    if not p: raise HTTPException(404,"Case not found")
    return {"dossier":p,"validation":validate_export(p)}
