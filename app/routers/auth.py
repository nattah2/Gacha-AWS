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
from service          import first_login_today
import models

router = APIRouter()

def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(bearer), db: Session = Depends(get_session)) -> models.AccountDB:
    token = credentials.credentials
    payload = decode_access_token(token)
    uid = UUID(payload["sub"])
    user = db.exec(select(models.AccountDB).where(models.AccountDB.uid == uid)).first()
    if user is None:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@router.post("/register/", tags=["users"], response_model=AuthJWT)
async def register_account(account : AccountCreate, db: Session = Depends(get_session)):
    new_account = create_user(account, db)
    jwt_token   = create_access_token(data={"sub": str(new_account.uid)})  # Generate token in endpoint
    return jwt_token

@router.post("/login/", tags=["users"], response_model=dict)
async def login_account(login : AccountCreate, db: Session = Depends(get_session)):
    account = authenticate_user(login.username, login.password, db)
    if account == None:
        raise HTTPException(status_code=401, detail="Login Information Incorrect")
    else:
        jwt_token   = create_access_token(data={"sub": str(account.uid)})  # Generate token in endpoint
        print("Hey, it's your first login today!" if first_login_today(account.last_login) else "Not your first login today!")
        return {"token": jwt_token, "user": {"uid": account.uid, "username": account.username}}
    

"""
TODO DEPENDS(Get_USER). <- func that defines ohw to get shit
"""

@router.get("/whoami", tags=["users"])
async def who_am_i(credentials: Annotated[HTTPAuthorizationCredentials, Depends(bearer)],
                   db: Session = Depends(get_session)):
    return get_current_user(credentials, db)

