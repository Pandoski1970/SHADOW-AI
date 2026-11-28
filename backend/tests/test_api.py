import os, tempfile
from uuid import uuid4
os.environ["DATABASE_URL"]="sqlite:///./data/test.db"
from fastapi.testclient import TestClient
from app.main import app
from app.core import build_research_graph
client=TestClient(app)
def test_health(): assert client.get("/health").json()["status"] == "ok"
def test_research_requires_approval():
    result=client.post("/api/v1/research",json={"query":"Test investigation"}).json()
    assert result["state"] == "WAITING"
def test_case_and_export():
    case=client.post("/api/v1/cases",json={"title":f"Test Case {uuid4()}","country":"Italy"}).json()
    preview=client.get(f"/api/v1/cases/{case['id']}/export/preview").json()
    assert preview["validation"]["valid"] is True

def test_langgraph_preserves_approval_gate():
    output=build_research_graph().invoke({"query":"Case test","country":None,"approved":False,"output":{}})["output"]
    assert output["candidates"] == []
    assert "approval" in output["message"].lower()

def test_haystack_retrieval_keeps_source_provenance():
    from app.integrations.retrieval import retrieve
    matches=retrieve("evidence", [{"source_id":17, "text":"Documented evidence from a public record."}])
    assert matches[0]["source_id"] == 17
