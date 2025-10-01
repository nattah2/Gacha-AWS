#!/usr/bin/env python3

from fastapi import FastAPI, HTTPException, Depends, status
from pydantic import BaseModel
from typing import None
import models
from models import Currency
from database import engine, SessionLocal # Check engine
from sqlalchemy import Column, Integer, String, UUID as SQL_UUID, DateTime, ForeignKey, Float, func
from sqlalchemy.orm import session

app = FastAPI()
models.Base.metadata.create_all(bind=engine)

class Item(BaseModel):
    name: str
    price: float
    is_offer: bool | None = None

@app.get("/")
async def get_main():
    return {"version": "0.0.1"}

@app.get("/items/")
async def get_item():
    return {"message": "Item received", "item_name": "cocks"}

@app.post("/items/")
async def create_item(item: Item):
    return {"message": "Item received", "item_name": item.name}

@app.get("/{account_id}/wallet")
async def fetch_wallet(account_id: UUID, amount: float, currency: Currency):
    return {"Do Something": "LMAO"}

@app.post("/{account_id}/wallet")
async def update_wallet(account_id: UUID, amount: float, currency: Currency):
    if currency==Currency.PREMIUM:
        print("Updating Premium Currency")
    elif currency==Currency.FRAGMENT:
        print("Updating Soft Currency")
