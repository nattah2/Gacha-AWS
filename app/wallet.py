#!/usr/bin/env python3

@app.get('/')
async def update_wallet():
    results = await some_library()
    return results
