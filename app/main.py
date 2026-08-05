from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database.database import Base, engine

from app.models.document import Document
from app.models.analysis import Analysis
from app.models.chat_message import ChatMessage

from app.api.scrub import router as scrub_router
from app.api.analyze import router as analyze_router
from app.api.chat import router as chat_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Financial PII Scrubber API"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:9000",
        "http://127.0.0.1:9000",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(scrub_router)
app.include_router(analyze_router)
app.include_router(chat_router)

@app.get("/")
def root():
    return {
        "message": "Financial PII Scrubber API is running."
    }