from fastapi import FastAPI, HTTPException, Depends
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session
import string
import random

from . import models, schemas
from .database import engine, get_db

models.Base.metadata.create_all(bind=engine)

app = FastAPI()

# Domain for the short links
BASE_URL = "http://127.0.0.1:8000/"

# Generate a random short ID
def generate_short_id(num_chars=6):
    return ''.join(random.choices(string.ascii_letters + string.digits, k=num_chars))

def get_url_by_short_id(db: Session, short_id: str):
    return db.query(models.URL).filter(models.URL.short_id == short_id).first()

def create_short_url(db: Session, original_url: str):
    short_id = generate_short_id()
    while get_url_by_short_id(db, short_id):
        short_id = generate_short_id()
    
    db_url = models.URL(original_url=original_url, short_id=short_id)
    db.add(db_url)
    db.commit()
    db.refresh(db_url)
    return db_url

@app.post("/shorten", response_model=schemas.URLInfo)
def shorten_url(item: schemas.URLCreate, db: Session = Depends(get_db)):
    db_url = create_short_url(db=db, original_url=str(item.url))
    return {"short_url": BASE_URL + db_url.short_id}

@app.get("/{short_id}")
def redirect_url(short_id: str, db: Session = Depends(get_db)):
    db_url = get_url_by_short_id(db, short_id)
    if db_url:
        return RedirectResponse(url=db_url.original_url, status_code=301)
    raise HTTPException(status_code=404, detail="URL not found")
