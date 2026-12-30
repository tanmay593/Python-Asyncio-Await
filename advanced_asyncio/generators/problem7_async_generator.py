import asyncio

async def temperature_stream():
    for i in [25, 28, 30, 32, 35]:
        
        if i > 28:
            await asyncio.sleep(1)
            yield (i*9/5)+32

async def main():
    async for temp in temperature_stream():
        print(temp)

asyncio.run(main())