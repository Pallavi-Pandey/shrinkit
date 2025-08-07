from pydantic import BaseModel, HttpUrl

class URLBase(BaseModel):
    url: HttpUrl

class URLCreate(URLBase):
    pass

class URLInfo(BaseModel):
    short_url: str

class URL(URLBase):
    id: int
    short_id: str

    class Config:
        from_attributes = True
