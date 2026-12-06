"""Marriage Management — wedding events, guests, RSVP, budget, seating planner."""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from src.seating import plan_seating

app = FastAPI(title="Marriage Management API", version="1.0.0")
import os
from fastapi.staticfiles import StaticFiles
if os.path.isdir("static"):
    app.mount("/ui", StaticFiles(directory="static", html=True), name="ui")
EVENTS: list[dict] = [{"id": 1, "name": "Muktadir & Ayesha — Wedding", "date": "2027-02-14",
                       "venue": "Dhaka Convention Hall", "budget_bdt": 1500000}]
GUESTS: list[dict] = [
    {"id": 1, "name": "Rahim Uddin", "family": "Bride", "rsvp": "yes"},
    {"id": 2, "name": "Karim Uddin", "family": "Bride", "rsvp": "yes"},
    {"id": 3, "name": "Shahriar Ahmed", "family": "Groom", "rsvp": "pending"},
    {"id": 4, "name": "Mehedi Hasan", "family": "Groom", "rsvp": "yes"},
]
EXPENSES: list[dict] = [
    {"id": 1, "event_id": 1, "category": "Venue", "amount_bdt": 400000, "note": "Hall booking"},
    {"id": 2, "event_id": 1, "category": "Catering", "amount_bdt": 350000, "note": "500 guests"},
]

class EventCreate(BaseModel):
    name: str; date: str; venue: str = ""; budget_bdt: int = Field(ge=0)

class GuestCreate(BaseModel):
    name: str; family: str = "Friends"; rsvp: str = "pending"

class RsvpUpdate(BaseModel):
    rsvp: str  # yes | no | pending

class ExpenseCreate(BaseModel):
    event_id: int; category: str; amount_bdt: int = Field(ge=0); note: str = ""

@app.get("/health")
def health():
    return {"status": "ok", "service": "marriage-management"}

@app.get("/events")
def events():
    return {"events": EVENTS}

@app.post("/events", status_code=201)
def add_event(e: EventCreate):
    rec = {"id": len(EVENTS) + 1, **e.model_dump()}; EVENTS.append(rec); return rec

@app.get("/guests")
def guests(rsvp: str | None = None):
    out = GUESTS if not rsvp else [g for g in GUESTS if g["rsvp"] == rsvp]
    return {"guests": out, "count": len(out)}

@app.post("/guests", status_code=201)
def add_guest(g: GuestCreate):
    rec = {"id": len(GUESTS) + 1, **g.model_dump()}; GUESTS.append(rec); return rec

@app.post("/rsvp/{guest_id}")
def rsvp(guest_id: int, upd: RsvpUpdate):
    if upd.rsvp not in ("yes", "no", "pending"):
        raise HTTPException(400, "rsvp must be yes, no or pending")
    for g in GUESTS:
        if g["id"] == guest_id:
            g["rsvp"] = upd.rsvp; return g
    raise HTTPException(404, "Guest not found")

@app.get("/budget")
def budget(event_id: int = 1):
    ev = next((e for e in EVENTS if e["id"] == event_id), None)
    if not ev:
        raise HTTPException(404, "Event not found")
    spent = sum(x["amount_bdt"] for x in EXPENSES if x["event_id"] == event_id)
    return {"event_id": event_id, "budget_bdt": ev["budget_bdt"], "spent_bdt": spent,
            "remaining_bdt": ev["budget_bdt"] - spent,
            "expenses": [x for x in EXPENSES if x["event_id"] == event_id]}

@app.post("/budget", status_code=201)
def add_expense(x: ExpenseCreate):
    if not any(e["id"] == x.event_id for e in EVENTS):
        raise HTTPException(404, "Event not found")
    rec = {"id": len(EXPENSES) + 1, **x.model_dump()}; EXPENSES.append(rec); return rec

@app.get("/seating")
def seating(table_size: int = 8):
    attending = [g for g in GUESTS if g["rsvp"] == "yes"]
    return {"tables": plan_seating(attending, table_size), "guests_seated": len(attending)}
