#!/usr/bin/env python3


from os                import CLD_CONTINUED
from fastapi           import APIRouter, Depends, HTTPException
from fastapi.responses import FileResponse
from config            import CDN_SERVER
import models
import pathlib
import json

router = APIRouter()

@router.get("/packs/", tags=["pack"])
async def list_packs():
    with open(f"{CDN_SERVER}/manifest.json") as file:
        file_content = file.read()
        print(file_content)
    return json.dumps(file_content, separators=(',', ':'))

          


@router.get("/packs/{pack_name}", tags=["pack"])
async def get_packs(pack_name: str):
    with open(f"{CDN_SERVER}/packs/{pack_name}.json") as file:
        file_content = file.read()
        if file_content:
            print(file_content)
            return {"location" : f"{CDN_SERVER}/packs/{pack_name}.json"}
    return {"Error": "Not Found"}
