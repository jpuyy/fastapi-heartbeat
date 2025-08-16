# client_async.py
import asyncio
import httpx

async def main():
    url = "http://127.0.0.1:8000/longtask"
    async with httpx.AsyncClient(timeout=None) as client:
        async with client.stream("GET", url) as response:
            async for line in response.aiter_lines():
                if line:
                    if "waiting" in line:
                        print("⏳ Heartbeat:", line)
                    else:
                        print("✅ Final result:", line)

if __name__ == "__main__":
    asyncio.run(main())