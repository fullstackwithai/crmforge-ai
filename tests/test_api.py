from fastapi.testclient import TestClient
from app.main import app
client=TestClient(app)
def test_health():
    assert client.get("/api/health").json()["status"]=="ok"
def test_dashboard():
    assert client.get("/api/dashboard").json()["leads"]>=2
def test_lead_scoring():
    data=client.post("/api/leads",json={"name":"A","company":"B","email":"a@b.com","employees":300,"budget":25000,"engagement":10}).json()
    assert data["band"]=="hot"
def test_email_draft():
    data=client.post("/api/ai/draft-email",json={"name":"Maya","company":"Northstar","goal":"automation"}).json()
    assert "Maya" in data["draft"] and "Arsim Shefkiu" in data["draft"]
