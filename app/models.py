#!/usr/bin/env python3

"""
FILE: models.py
PURPOSE: This file contains all SQLModel database models that represent the tables in the database.
These models define the structure of the data (columns, types, constraints, relationships) and are used
by SQLAlchemy/SQLModel to create tables, perform queries, and handle relationships.
They also double as Pydantic models for validation and serialization (e.g., in FastAPI responses).

USED BY:
- database.py (to create tables with SQLModel.metadata.create_all())
- crud.py (for all CRUD operations and queries)
- routers/*.py (directly or via CRUD functions for reading/writing data)
- security.py (likely for user/account-related operations)
- schemas.py (if you define separate API schemas that inherit from or reference these models)
"""

from __future__ import annotations
from typing import Optional
from datetime import datetime
from enum import Enum
import uuid

from sqlmodel import SQLModel, Field, Relationship, Column #, CheckConstraint
from sqlalchemy import Enum as SQLEnum

class Currency(Enum):
    """Available currency types in the wallet system."""
    PREMIUM = 1
    FRAGMENT = 2


class WalletDB(SQLModel, table=True):
    """
    Represents the wallet table (one-to-one with AccountDB).
    Stores premium and soft (fragment) currency balances for each account.
    """
    account_id: uuid.UUID = Field(
        foreign_key="accountdb.uid",
        primary_key=True
    )
    balance_prem: float = Field(default=0.0)
    balance_soft: float = Field(default=0.0)

class AccountDB(SQLModel, table=True):
    """
    Represents the 'accountdb' table in the database.
    Stores core user account information.
    """
    uid: uuid.UUID = Field(
        default_factory=uuid.uuid4,
        primary_key=True,
        index=True
    )
    username: str         = Field(max_length=50, nullable=False, unique=True)
    email: Optional[str]  = Field(default=None, max_length=255, unique=True)
    password_hash: str    = Field(nullable=False)
    screenname: str       = Field(max_length=50, nullable=False, unique=False)
    first_login: datetime = Field(default_factory=datetime.now)
    last_login: datetime  = Field(default_factory=datetime.now)
    account_exp: int      = Field(default=0, nullable=False)
    is_developer: bool    = Field(default=False, nullable=False)

    # wallet: WalletDB = Relationship(back_populates="account")

    @property
    def account_lvl(self) -> float:
        return pow(self.account_exp, 1.0 / 3.0)

"""
This table represents a character object in the game.
"""

class ObjectRarity(Enum):
    FIVE_STAR  = 5
    FOUR_STAR  = 4
    THREE_STAR = 3
    TWO_STAR   = 2
    ONE_STAR   = 1

class CharacterTypeDB(SQLModel, table=True):
    id: int = Field(
        default=None, 
        primary_key=True,
        index=True,
        unique=True
    )
    name: str = Field(max_length=50, nullable=False, unique=True)
    star: ObjectRarity = Field(
        sa_column=Column(SQLEnum(ObjectRarity))
    )

class CharacterInventoryDB(SQLModel, table=True):
    id: int = Field(
        default=None,
        primary_key=True,  
        index=True
    )
    account_id: uuid.UUID = Field(
        foreign_key="accountdb.uid",
        index=True
    )
    character_id: int = Field(
        foreign_key="charactertypedb.id",
    )
    exp: int = Field(default=0)     
    obtain_date: datetime = Field(default_factory=datetime.now)
    copies: int = Field(
        default=0,
        ge=0,  
        le=6   
    )

    def calculate_level_from_exp(self, exp) -> int:
        return exp / 2

    @property
    def level(self) -> int:
        return self.calculate_level_from_exp(self.exp)  

WalletDB.account             = Relationship(back_populates="wallet", sa_relationship_kwargs={"uselist": False})
AccountDB.wallet             = Relationship(back_populates="account", sa_relationship_kwargs={"uselist": False})
CharacterInventoryDB.account = Relationship(back_populates="account", sa_relationship_kwargs={"uselist": False})
AccountDB.characters = Relationship(back_populates="account")  # Add this
WalletDB.model_rebuild()
AccountDB.model_rebuild()
CharacterInventoryDB.model_rebuild()
