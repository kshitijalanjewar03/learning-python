# AsyncIO tasks
import asyncio
async def worker(id, delay):
    await asyncio.sleep(delay)
    return f"Worker {id} done"
async def main():
    res = await asyncio.gather(worker(1, 0.1), worker(2, 0.2))
    print(res)
asyncio.run(main())

# Refactored for optimized speed and memory performance.
