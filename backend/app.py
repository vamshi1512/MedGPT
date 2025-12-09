from flask import Flask, request, jsonify, g
from flask_cors import CORS
from sqlalchemy.orm import Session

from config import Config
from db import Base, engine, SessionLocal
from models import PatientNote, AuditLog, EvaluationResult
from auth import auth_bp, login_required
from services.phi_redaction import redact_phi
from services.triage_rules import classify_triage
from services.entity_extraction import extract_entities
from services.llm_service import generate_summary
from evaluation import precision_recall_f1

app = Flask(__name__)
app.config["SECRET_KEY"] = Config.SECRET_KEY
CORS(app, supports_credentials=True)

app.register_blueprint(auth_bp)

Base.metadata.create_all(bind=engine)

def get_db() -> Session:
    return SessionLocal()

def log_action(db: Session, user_id: int, action: str, details: str = ""):
    log = AuditLog(user_id=user_id, action=action, details=details)
    db.add(log)
    db.commit()

@app.route("/api/notes", methods=["POST"])
@login_required
def create_note():
    db = get_db()
    data = request.json or {}

    patient_id = data.get("patient_id", "UNKNOWN")
    raw_text = data.get("note", "")
    vitals = data.get("vitals", {})
    consent = bool(data.get("consent", False))

    if not consent:
        return jsonify({"error": "Consent is required to process data"}), 400

    redacted_text, phi_stats = redact_phi(raw_text)
    summary = generate_summary(redacted_text)
    triage_level = classify_triage(vitals, raw_text)

    note = PatientNote(
        patient_id=patient_id,
        raw_text=raw_text,
        redacted_text=redacted_text,
        summary=summary,
        triage_level=triage_level,
    )
    db.add(note)
    db.commit()
    db.refresh(note)

    log_action(
        db, g.user_id,
        action="CREATE_NOTE",
        details=f"note_id={note.id};phi_stats={phi_stats}"
    )

    return jsonify({
        "note_id": note.id,
        "patient_id": note.patient_id,
        "summary": note.summary,
        "triage_level": note.triage_level,
        "phi_stats": phi_stats,
    })

@app.route("/api/notes/<int:note_id>/entities", methods=["GET"])
@login_required
def get_entities(note_id: int):
    db = get_db()
    note = db.query(PatientNote).filter(PatientNote.id == note_id).first()
    if not note:
        return jsonify({"error": "Note not found"}), 404

    entities = extract_entities(note.redacted_text)
    log_action(db, g.user_id, "EXTRACT_ENTITIES", details=f"note_id={note_id}")

    return jsonify({"note_id": note_id, "entities": entities})

@app.route("/api/notes/<int:note_id>", methods=["GET"])
@login_required
def get_note(note_id: int):
    db = get_db()
    note = db.query(PatientNote).filter(PatientNote.id == note_id).first()
    if not note:
        return jsonify({"error": "Note not found"}), 404

    return jsonify({
        "note_id": note.id,
        "patient_id": note.patient_id,
        "summary": note.summary,
        "triage_level": note.triage_level,
        "created_at": note.created_at.isoformat(),
    })

@app.route("/api/evaluate/entities", methods=["POST"])
@login_required
def evaluate_entities():
    db = get_db()
    data = request.json or {}
    predicted = data.get("predicted", [])
    gold = data.get("gold", [])

    results = precision_recall_f1(predicted, gold)

    eval_row = EvaluationResult(
        note_id=data.get("note_id"),
        metric_name="entity-level-f1",
        score=str(results["f1"])
    )
    db.add(eval_row)
    db.commit()

    log_action(db, g.user_id, "EVALUATE_ENTITIES", details=str(results))

    return jsonify(results)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=Config.PORT, debug=Config.DEBUG)
