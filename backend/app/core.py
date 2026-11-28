"""LangGraph orchestration for traceable, approval-gated investigation tasks."""
import os
from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from sqlalchemy.orm import Session
from .models import Task, AgentRun, AuditLog
from .integrations.observability import trace
from .integrations.scout import discover

AGENTS = {
 "SCOUT":"Finds candidate cases from approved public sources.", "INVESTIGATOR":"Builds structured case dossiers.",
 "VERIFIER":"Cross-checks claims and flags disagreements.", "MEDIA":"Catalogues licensed visual evidence.",
 "TIMELINE":"Orders sourced events and detects temporal conflicts.", "AUDITOR":"Checks completeness, provenance and consistency."
}
class ResearchState(TypedDict):
    query: str
    country: str | None
    approved: bool
    output: dict

def scout_node(state: ResearchState) -> dict:
    if not state["approved"]:
        return {"output": {"candidates": [], "message": "Human approval is required before external collection."}}
    try:
        candidates = discover(state["query"], state["country"])
        return {"output": {"query": state["query"], "country": state["country"], "candidates": candidates}}
    except Exception as error:
        return {"output": {"query": state["query"], "candidates": [], "provider_error": type(error).__name__}}

def build_research_graph():
    graph = StateGraph(ResearchState)
    graph.add_node("scout", scout_node)
    graph.add_edge(START, "scout")
    graph.add_edge("scout", END)
    return graph.compile()

class ShadowCore:
    def create_research(self, db: Session, query: str, country: str | None, approved: bool):
        task = Task(type="RESEARCH", state="PENDING", payload={"query":query,"country":country,"approved_external_collection":approved})
        db.add(task); db.flush()
        collection_enabled = os.getenv("EXTERNAL_COLLECTION_ALLOWED", "false").lower() == "true"
        if not approved or not collection_enabled:
            task.state = "WAITING"; task.result = {"reason":"Human approval and EXTERNAL_COLLECTION_ALLOWED=true are required before external collection."}
        else:
            task.state = "RUNNING"
            with trace("shadow.research", {"task_id": task.id, "agent": "SCOUT"}):
                output = build_research_graph().invoke({"query":query, "country":country, "approved":True, "output":{}})["output"]
            db.add(AgentRun(agent="SCOUT", task_id=task.id, status="COMPLETED", output=output))
            task.state = "REVIEW"; task.result = output
        db.add(AuditLog(action="research_requested", detail={"task_id":task.id,"approved":approved}))
        db.commit(); db.refresh(task); return task
