#!/usr/bin/env python3

"""
FILE: schemas/auth.py
PURPOSE: 

DEPENDS ON: 
USED BY: 
"""

from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime

class AuthJWT(BaseModel):
    token      : str
    expires_at : datetime
    token_type : str


    # Add other optional fields you allow updating
    # Do NOT include password_hash here
