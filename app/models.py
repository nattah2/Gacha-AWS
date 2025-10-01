#!/usr/bin/env python3

from pydantic import BaseModel
from sqlalchemy.ext.hybrid import hybrid_property
from sqlalchemy import Column, Integer, String, UUID as SQL_UUID, DateTime, ForeignKey, Float, func
from sqlalchemy.orm import declarative_base
import uuid
from datetime import datetime
from enum import Enum

Base = declarative_base()

# TODO CHECK DATETIME

class AccountDB(Base):
    __tablename__ = "accounts"

    uid           = Column(SQL_UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    username      = Column(String(50), nullable=False, unique=True)
    email         = Column(String(255), nullable=True, unique=True)
    password_hash = Column(String, nullable=False)
    first_login   = Column(DateTime, default=datetime)
    last_login    = Column(DateTime, default=datetime, onupdate=datetime)
    account_exp   = Column(Integer, nullable=False)

    # TODO Modularize this.

    @hybrid_property
    def account_lvl(self):
        return func.pow(self.account_exp, 1.0 / 3.0)

class Currency(Enum):
    PREMIUM  = 1
    FRAGMENT = 2

class WalletDB(Base):
    __tablename__ = "wallet"

    account_id   = Column(SQL_UUID(as_uuid=True), ForeignKey("accounts.uid"), primary_key=True)
    balance_prem = Column(Float, default=0.0)
    balance_soft = Column(Float, default=0.0)

