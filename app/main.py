#!/usr/bin/env python3

"""
FILE: filename.py
PURPOSE: One sentence about what this file does
CONTAINS: Bullet list of what's inside
DEPENDS ON: What other files this needs
USED BY: What files use this one
"""

from contextlib import asynccontextmanager
from database import create_db_and_tables, get_session
from fastapi import FastAPI
from routers import user, auth, fetch_pack

"""
Define the lifespan, and start the app.
"""

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Application is starting up!")
    # create_db_and_tables()
    yield
    print("Application is shutting down!")

app = FastAPI(lifespan=lifespan)
app.include_router(user.router)
app.include_router(auth.router)
app.include_router(fetch_pack.router)

@app.get("/")
async def get_main():
    return {"version": "0.0.1"}
