from fastapi import FastAPI
from fastapi.responses import StreamingResponse
import asyncio

app = FastAPI()

async def slow_big_data_query():
    await asyncio.sleep(700)
    return {"rows": 123, "status": "done"}

@app.get("/longtask")
async def longtask():
    async def event_stream():
        task = asyncio.create_task(slow_big_data_query())
        while not task.done():
            yield b'{"status": "waiting"}\n'
            await asyncio.sleep(5)
        result = await task
        yield (str(result) + "\n").encode()
    return StreamingResponse(event_stream(), media_type="application/json")


@app.get("/longtasknoheartbeat")
async def longtask():
    async def event_stream():
        task = asyncio.create_task(slow_big_data_query())
        while not task.done():
            # yield b'{"status": "waiting"}\n'
            await asyncio.sleep(5)
        result = await task
        yield (str(result) + "\n").encode()
    return StreamingResponse(event_stream(), media_type="application/json")