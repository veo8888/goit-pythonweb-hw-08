from fastapi import FastAPI
from app.database import engine
from app import models, contacts

# create tables (for development only)
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Contacts API")
app.include_router(contacts.router)


@app.get("/")
def root():
    return {"msg": "Contacts API. Visit /docs for Swagger UI"}
