from fastapi import FastAPI
from dotenv import load_dotenv
from app.upload import router as upload_router
from app.database import Base, engine
from fastapi.middleware.cors import CORSMiddleware

import os

load_dotenv()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(upload_router)

os.makedirs("temp", exist_ok=True)

Base.metadata.create_all(bind=engine)
