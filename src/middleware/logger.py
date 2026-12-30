from fastapi import FastAPI, Depends, Request
from enum import Enum
from src.config import config
import time
import datetime
import json
from starlette.concurrency import iterate_in_threadpool

class LogDirection(Enum):
    INCOMING = 1
    OUTCOMING = 2

def formatLog(request: Request, direction : LogDirection) -> str:
    return f'{datetime.datetime.now().strftime("%H:%M:%S")} {request.client.host} {request.method} {direction.name} {request.url}'

async def logger(request : Request, call_next):
    print(formatLog(request, LogDirection.INCOMING))
    """ if(config["DEBUG"]): print(f"BODY: {await request.body()}") """
    response = await call_next(request)
    print(formatLog(request, LogDirection.OUTCOMING))
    """ if(config["DEBUG"]):
        response_body = [chunk async for chunk in response.body_iterator]
        response.body_iterator = iterate_in_threadpool(iter(response_body))
        print(f"response_body={response_body[0].decode()}") """
    return response

