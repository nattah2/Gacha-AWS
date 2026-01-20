#!/usr/bin/env python3


"""
FILE: schemas/user.py
PURPOSE: 

DEPENDS ON: 
USED BY: 
"""

from pydantic import BaseModel, EmailStr
from typing import Optional
from uuid import UUID
from datetime import datetime

class AccountCreate(BaseModel):
    username : str
    email    : Optional[EmailStr] = None
    password : str  

class AccountUpdate(BaseModel):
    username    : Optional[str] = None
    email       : Optional[EmailStr] = None
    password    : Optional[str] = None
    last_login  : Optional[datetime] = None
    account_exp : Optional[int] = None

class AccountRead(BaseModel):
    uid         : UUID
    username    : str
    email       : Optional[str]
    first_login : datetime
    last_login  : datetime
    account_exp : int
    account_lvl : float  

    class Config:
        from_attributes = True  # Allows creating from SQLModel instances
