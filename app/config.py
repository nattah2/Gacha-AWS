#!/usr/bin/env python3

"""
FILE: config.py
PURPOSE: This file conains global variables that are used in other areas of the file,
e.g. secrets and paths. It doesn't matter whether or not we actually reuse this stuff,
but anything that isn't hard coded should go here. 
USED BY: Database [DATABASE_URL]
"""

import logging

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

GAME_VERSION                = "0.0.1"

DATABASE_FILE               = "./database.db"
DATABASE_URL                = f"sqlite:///{DATABASE_FILE}"

ACCESS_TOKEN_EXPIRE_MINUTES = 60
CONNECT_ARGS                = None
DUMMY_HASH                  = b"$2b$12$Kb7e5zCPlzvHg9ZpRJK7e.YBZsWZnqj/SG4eS2A3Yk5C23w6a7WPS"  # pre-generated
SECRET_KEY                  = "63f4945d921d599f27ae4fdf5bada3f1"
JWT_ALGORITHM               = "HS256"

# CDN_SERVER                  = "localhost:5172/content"
CDN_SERVER                  = "../content"
CONTENT_ROOT                = "/home/nt/Projects/Gacha-AWS/content" #TODO FIX THIS!

