import asyncio
import uvicorn
import logging
from fastapi_bootstrap import app

async def main():
   logging.basicConfig(level=logging.INFO)

if __name__ == "__main__":
    uvicorn.run("main:app")
