from fastapi.testclient import TestClient
from src.main import app
from src.seating import plan_seating
client = TestClient(app)

def test_health_events():
    assert client.get("/health").json()["status"] == "ok"
    assert len(client.get("/events").json()["events"]) >= 1

def test_guests_rsvp():
    assert client.get("/guests?rsvp=yes").json()["count"] >= 3
    r = client.post("/rsvp/3", json={"rsvp": "yes"})
    assert r.status_code == 200 and r.json()["rsvp"] == "yes"
    assert client.post("/rsvp/3", json={"rsvp": "maybe"}).status_code == 400
    assert client.post("/rsvp/99", json={"rsvp": "yes"}).status_code == 404
    r = client.post("/guests", json={"name": "New Guest", "family": "Bride"})
    assert r.status_code == 201

def test_budget():
    b = client.get("/budget?event_id=1").json()
    assert b["spent_bdt"] == 750000 and b["remaining_bdt"] == 750000
    r = client.post("/budget", json={"event_id": 1, "category": "Decor", "amount_bdt": 50000})
    assert r.status_code == 201
    assert client.get("/budget?event_id=1").json()["remaining_bdt"] == 700000

def test_seating():
    tables = plan_seating([{"name": f"G{i}", "family": "A"} for i in range(10)], table_size=8)
    assert len(tables) == 2 and tables[0]["seats_used"] == 8
    s = client.get("/seating?table_size=8").json()
    assert s["guests_seated"] >= 3 and len(s["tables"]) >= 1
