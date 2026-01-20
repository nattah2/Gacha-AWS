#!/usr/bin/env python3

from fastapi          import APIRouter, Depends, HTTPException
# from fastapi        import security
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
# from fastapi_users import authentication
from sqlmodel         import Field, Session, SQLModel, create_engine, select, text
from security         import create_access_token, decode_access_token, bearer
from uuid             import UUID
from database         import SessionDependency, get_session
from crud             import create_user, authenticate_user
from schemas.account  import AccountRead, AccountCreate
from schemas.auth     import AuthJWT
from typing           import Annotated
import models

router = APIRouter()

@router.get("/users/", tags=["users"], response_model=list[AccountRead])
async def list_users(db: Session = Depends(get_session)):
    users = db.exec(select(models.AccountDB)).all()
    return users

@router.get("/users/{uid}", tags=["users"], response_model=AccountRead)
async def list_some_user(uid: UUID, db: Session = Depends(get_session)):
    user = db.exec(select(models.AccountDB).where(models.AccountDB.uid == uid)).first()
    if user == None:
        raise HTTPException(status_code=404, detail="User Not Found")
    return user


