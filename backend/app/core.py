"""Deterministic orchestration boundary. Replace adapters with LangGraph in production."""
from sqlalchemy.orm import Session
from .models import Task, AgentRun, AuditLog
AGENTS = {
 "SCOUT":"Finds candidate cases from approved public sources.", "INVESTIGATOR":"Builds structured case dossiers.",
 "VERIFIER":"Cross-checks claims and flags disagreements.", "MEDIA":"Catalogues licensed visual evidence.",
 "TIMELINE":"Orders sourced events and detects temporal conflicts.", "AUDITOR":"Checks completeness, provenance and consistency."
}
class ShadowCore:
    def create_research(self, db: Session, query: str, country: str | None, approved: bool):
        task = Task(type="RESEARCH", state="PENDING", payload={"query":query,"country":country,"approved_external_collection":approved})
        db.add(task); db.flush()
        if not approved:
            task.state = "WAITING"; task.result = {"reason":"Human approval is required before external collection."}
        else:
            task.state = "RUNNING"
            output = scout(query, country)
            db.add(AgentRun(agent="SCOUT", task_id=task.id, status="COMPLETED", output=output))
            task.state = "REVIEW"; task.result = output
        db.add(AuditLog(action="research_requested", detail={"task_id":task.id,"approved":approved}))
        db.commit(); db.refresh(task); return task
def scout(query: str, country: str | None):
    # No network calls here: search connectors are intentionally injected after human approval.
    return {"query":query,"country":country,"candidates":[],"message":"Scout is ready; configure an approved search provider to collect candidates."}
