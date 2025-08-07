from fastapi import FastAPI, HTTPException
from fastapi.responses import RedirectResponse
from pydantic import BaseModel, HttpUrl
import string
import random

app = FastAPI()

# In-memory database for URLs
url_store = {}

# Domain for the short links
BASE_URL = "http://127.0.0.1:8000/"

class URLItem(BaseModel):
    url: HttpUrl

# Generate a random short ID
def generate_short_id(num_chars=6):
    return ''.join(random.choices(string.ascii_letters + string.digits, k=num_chars))

@app.post("/shorten")
async def shorten_url(item: URLItem):
    original_url = str(item.url)

    short_id = generate_short_id()
    while short_id in url_store:
        short_id = generate_short_id()

    url_store[short_id] = original_url
    short_url = BASE_URL + short_id

    return {"short_url": short_url}

@app.get("/{short_id}")
async def redirect_url(short_id: str):
    original_url = url_store.get(short_id)
    if original_url:
        return RedirectResponse(url=original_url, status_code=301)
    raise HTTPException(status_code=404, detail="URL not found")
