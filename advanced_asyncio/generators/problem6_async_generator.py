import asyncio

async def data_stream():
    for i in range(1,6):
        await asyncio.sleep(1)
        record = {
            'id' : i,
            'value' : i*100
        }
        yield record

async def consumer_a():
    async for record in data_stream():
        print("id", record['id'])


async def consumer_b():
    async for record in data_stream():
        print("value", record['value'])

async def main():
    await asyncio.gather(
        consumer_a(),
        consumer_b()
    )

asyncio.run(main())