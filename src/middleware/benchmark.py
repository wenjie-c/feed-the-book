from fastapi import FastAPI, Depends, Request
import time

async def benchmark(request: Request, call_next):
    current = time.time()
    response = await call_next(request)
    total = time.time() - current
    print(f"Total seconds: ", total)
    return response