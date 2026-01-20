#!/usr/bin/env python3

"""
FILE: database.py
PURPOSE: This file contains functions that establish connections to the database.
Functionally, this is 

DEPENDS ON: SQLModel
USED BY: main.py
"""

from config   import DATABASE_URL, CONNECT_ARGS
from fastapi  import Depends, FastAPI, HTTPException
from sqlmodel import SQLModel, Session, \
                     create_engine
from typing   import Annotated

engine = create_engine(DATABASE_URL)

def create_db_and_tables():
    """
    This fuction is deprecated. The creation of the tables should be left to
    Alembic.
    """
    SQLModel.metadata.create_all(engine)

def get_session():
    with Session(engine) as session:
        yield session

SessionDependency = Annotated[Session, Depends(get_session)]
