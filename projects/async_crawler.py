# Stage 1: Async fetching skeleton
import asyncio
async def fetch_url(url):
    print(f"Fetching: {url}")
    await asyncio.sleep(0.5)
    return f"Content of {url}"
if __name__ == "__main__":
    asyncio.run(fetch_url("https://python.org"))
