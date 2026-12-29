import requests

from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session

from app.database import engine, Base, get_db
from app import models, schemas


# Create database tables
Base.metadata.create_all(bind=engine)


# Initialize FastAPI
app = FastAPI(
    title="Local AI CRUD API",
    description="Python With AI Internship Project",
    version="1.0.0"
)


# Home endpoint
@app.get("/")
def home():
    return {
        "message": "Local AI CRUD API is running!",
        "status": "success"
    }


# Create a new note
@app.post("/notes")
def create_note(note: schemas.NoteIn, db: Session = Depends(get_db)):

    new_note = models.Note(
        title=note.title,
        content=note.content
    )

    db.add(new_note)
    db.commit()
    db.refresh(new_note)

    return {
        "message": "Note created successfully",
        "note": {
            "id": new_note.id,
            "title": new_note.title,
            "content": new_note.content
        }
    }


# Get all notes
@app.get("/notes")
def get_notes(db: Session = Depends(get_db)):

    notes = db.query(models.Note).all()

    return {
        "message": "Notes retrieved successfully",
        "total_notes": len(notes),
        "notes": [
            {
                "id": note.id,
                "title": note.title,
                "content": note.content
            }
            for note in notes
        ]
    }


# Update an existing note
@app.put("/notes/{note_id}")
def update_note(
    note_id: int,
    note: schemas.NoteIn,
    db: Session = Depends(get_db)
):

    existing_note = db.query(models.Note).filter(
        models.Note.id == note_id
    ).first()

    if existing_note is None:
        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )

    existing_note.title = note.title
    existing_note.content = note.content

    db.commit()
    db.refresh(existing_note)

    return {
        "message": "Note updated successfully",
        "note": {
            "id": existing_note.id,
            "title": existing_note.title,
            "content": existing_note.content
        }
    }


# Delete an existing note
@app.delete("/notes/{note_id}")
def delete_note(note_id: int, db: Session = Depends(get_db)):

    existing_note = db.query(models.Note).filter(
        models.Note.id == note_id
    ).first()

    if existing_note is None:
        raise HTTPException(
            status_code=404,
            detail="Note not found"
        )

    deleted_note = {
        "id": existing_note.id,
        "title": existing_note.title,
        "content": existing_note.content
    }

    db.delete(existing_note)
    db.commit()

    return {
        "message": "Note deleted successfully",
        "note": deleted_note
    }


@app.post("/ai/ask")
def ask_ai(request: schemas.AIAskRequest, db: Session = Depends(get_db)):
    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "llama3.2:1b",
                "prompt": request.question,
                "stream": False
            },
            timeout=120
        )

        response.raise_for_status()
        answer = response.json()["response"]

        history = models.AIHistory(
            question=request.question,
            answer=answer
        )

        db.add(history)
        db.commit()
        db.refresh(history)

        return {
            "message": "AI response generated successfully",
            "id": history.id,
            "question": history.question,
            "answer": history.answer
        }

    except requests.RequestException as error:
        raise HTTPException(
            status_code=503,
            detail=f"Ollama service unavailable: {str(error)}"
        )


@app.get("/ai/history")
def get_ai_history(db: Session = Depends(get_db)):
    history = db.query(models.AIHistory).order_by(
        models.AIHistory.id.desc()
    ).all()

    return {
        "message": "AI history retrieved successfully",
        "total_records": len(history),
        "history": [
            {
                "id": item.id,
                "question": item.question,
                "answer": item.answer,
                "created_at": item.created_at
            }
            for item in history
        ]
    }
