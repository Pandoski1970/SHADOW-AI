import json, csv, io
from sqlalchemy.orm import Session
from .models import Case, Source, Claim
def dossier_payload(db: Session, case_id: int):
    case = db.get(Case, case_id)
    if not case: return None
    sources = db.query(Source).filter_by(case_id=case_id).all()
    claims = db.query(Claim).filter_by(case_id=case_id).all()
    return {"schema_version":"shadow.dossier.v1","case":{"id":case.id,"title":case.title,"country":case.country,"category":case.category,"status":case.status},"sources":[{"id":s.id,"url":s.url,"title":s.title,"reliability":s.reliability} for s in sources],"claims":[{"id":c.id,"text":c.text,"classification":c.classification,"source_id":c.source_id} for c in claims],"compatibility":{"dossier_web":"BLOCKED_PENDING_REAL_SCHEMA"}}
def validate_export(payload):
    unlinked = [c["id"] for c in payload["claims"] if c["classification"] in ("CONFIRMED","DOCUMENTED") and not c["source_id"]]
    return {"valid":not unlinked,"errors":[f"Claim {i} needs a source." for i in unlinked],"dossier_contract":"Unknown: target repository exposes no schema/API."}
