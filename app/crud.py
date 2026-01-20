#!/usr/bin/env python3

from sqlalchemy.exc import IntegrityError
from security import create_access_token, verify_password, hash_password
from sqlmodel import Session, select
from fastapi  import Depends, HTTPException
from schemas.account  import AccountCreate, AccountUpdate
from models   import AccountDB, WalletDB, CharacterTypeDB
from datetime import datetime
from uuid     import UUID
import logging
# from database import SessionDependency, get_session

###############################################################################
#                             User Oriented Stuff                             #
###############################################################################

logger = logging.getLogger(__name__)

def create_user(account : AccountCreate, db : Session):
    try:
        hashed      = hash_password(account.password)
        new_account = AccountDB(
            # uid         = default
            username      = account.username,
            password_hash = hashed,
            email         = account.email,
            first_login   = datetime.now(),
            last_login    = datetime.now(),
            account_exp   = 0,
        )
        new_wallet = WalletDB(
            account_id = new_account.uid,
            balance_prem = 0,
            balance_soft = 0
        )
        db.add(new_account)
        db.add(new_wallet)
        db.commit()
        db.refresh(new_account)
        db.refresh(new_wallet)
        return new_account
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=409, detail="Username or email already exists")
    except Exception as e:
        db.rollback()
        logger.error(f"Failed to create account : {e}")

def authenticate_user(username: str, password: str, db: Session):
    user = db.exec(select(AccountDB).where(AccountDB.username == username)).first()
    if user:
        if verify_password(password, user.password_hash):
            return user
    return None

def update_last_login(uid: UUID, db : Session):
    new_login_date = AccountUpdate(
        last_login=datetime.now()
    )
    return update_single_account(uid, new_login_date, db)

def update_single_account(uid: UUID, update: AccountUpdate, db : Session):
    try:
        user = db.exec(select(AccountDB).where(AccountDB.uid == uid)).first()
        if user:
            user_data = update.model_dump(exclude_unset=True)
            user.sqlmodel_update(user_data)
            db.add(user)
            db.commit()
            db.refresh(user)
            return user
    except Exception as e:
        logger.error(f"Failed to update account {uid}: {e}")
        db.rollback()
        raise
    

###########################################################################
#                                Character                                #
###########################################################################

def add_character_to_account(uid: UUID, cid: int):
    character = db.exec(select(CharacterTypeDB).where(CharacterTypeDB.id == cid))
    user = db.exec(select(AccountDB).where(AccountDB.uid == uid)).first()
    logger.info(f"Adding {character.name} to account: {user.uid}")
    pass
