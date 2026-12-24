from fastapi import FastAPI

from app.core.database import Base, engine
from app.models import product  # noqa: F401
from app.routes import products

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Inventory API", version="0.1.0")
app.include_router(products.router)


@app.get("/health")
def health():
    return {"status": "ok"}