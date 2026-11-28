import os, tempfile
os.environ["DATABASE_URL"]="sqlite:///./data/test.db"
from fastapi.testclient import TestClient
from app.main import app
client=TestClient(app)
def test_health(): assert client.get("/health").json()["status"] == "ok"
def test_research_requires_approval():
    result=client.post("/api/v1/research",json={"query":"Test investigation"}).json()
    assert result["state"] == "WAITING"
def test_case_and_export():
    case=client.post("/api/v1/cases",json={"title":"Test Case 2026","country":"Italy"}).json()
    preview=client.get(f"/api/v1/cases/{case['id']}/export/preview").json()
    assert preview["validation"]["valid"] is True
