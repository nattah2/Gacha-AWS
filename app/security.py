#!/usr/bin/env python3

from uuid import UUID
import bcrypt
import jwt
from config   import SECRET_KEY, JWT_ALGORITHM
from typing   import Optional
from datetime import datetime, timedelta

# I donn't know
from schemas.auth    import AuthJWT
from fastapi.security import HTTPBearer

bearer = HTTPBearer()

def hash_password(password: str) -> str:
    """
    Return a hash of the password.
    """
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
    return hashed.decode('utf-8') # should i do this

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Compare a plaintext password to a bcrypt hash.
    """
    try:
        return bcrypt.checkpw(plain_password.encode("utf-8"), hashed_password.encode('utf-8'))
    except Exception:
        return False

# TODO DOCUMENT and check variable names...?
def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    to_encode = data.copy()
    now = datetime.now()
    if expires_delta is not None:
        expire = now + expires_delta  
    else:
        expire = now + timedelta(hours=1)
    data['exp'] = expire
    data['iat'] = datetime.now()
    jwt_token   = jwt.encode(to_encode, SECRET_KEY, algorithm=JWT_ALGORITHM)
    encoded_jwt = AuthJWT( 
        token      = jwt_token,
        expires_at = expire,
        token_type = "bearer" # I guess maybe thisi should be an enunm???
    )
    return encoded_jwt

def decode_access_token(token: str) -> dict:
    decoded_payload = jwt.decode(
        token,
        SECRET_KEY,
        algorithms=JWT_ALGORITHM
    )
    return decoded_payload

    
