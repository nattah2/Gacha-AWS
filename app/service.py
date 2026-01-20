#!/usr/bin/env python3

from datetime import datetime
import os
import json
import hashlib
import sys
from config import GAME_VERSION

def first_login_today(date: datetime):
    return datetime.today().date() == date.date()

def generate_hash(file):
    BUF_SIZE = 65536  # TODO Make this config

    # md5 = hashlib.md5()
    sha1 = hashlib.sha1()

    with open(file, 'rb') as f:
        while True:
            data = f.read(BUF_SIZE)
            if not data:
                break
            sha1.update(data)
    return(sha1.hexdigest())

def generate_manifest(root_dir, manifest_id, manifest_name, manifest_description):
    """
    This function generates a manifest given a route.
    """
    manifest                = {}
    manifest["id"]          = manifest_id 
    manifest["name"]        = manifest_name
    manifest["description"] = manifest_description
    manifest["gameVersion"] = GAME_VERSION
    manifest["assets"]      = []
    for directory, subdirectories, files in os.walk(root_dir):
        for file in files:
            filename = os.path.basename(file)
            fullpath = os.path.join(directory, file)
            manifest["assets"].append({ # critical bug - same name filepaths
                "path" : fullpath, # maybe this is wrong
                "hash" : generate_hash(fullpath),
                "size" : os.path.getsize(fullpath)
            })
    OUTPUT_FILE="manifest.json" # TODO MAKE THIS CONFIG
    with open(OUTPUT_FILE, 'w') as json_file:
        json.dump(manifest, json_file, indent=4) # Using indent for human-readable formatting

def _prepare_download_from_pack(json):
    """
    This function takes 
    """
    for n in json["assets"]:
        print(f"We're downloading {n}")


generate_manifest("../content/assets", manifest_id="example-two", manifest_name="Example Two", manifest_description="Filler Description")
# exit()
# with open('../content/packs/starter_pack.json', 'r') as file:
#     content = json.load(file)
#     print(content)
#     _prepare_download_from_pack(content)
