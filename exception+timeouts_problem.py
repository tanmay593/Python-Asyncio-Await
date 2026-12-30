import asyncio

async def check_api_1():
    try:
        print("checking API #1...")
        async with asyncio.timeout(5):
            await asyncio.sleep(2)
        print("API #1 is healthy.")
        return "Healthy"
    except asyncio.TimeoutError:
        print("API #1 timed out")
        return "Timeout"

async def check_api_2():
    try:
        print("checking API #2...")
        async with asyncio.timeout(5):
            await asyncio.sleep(4)
        print("API #2 is healthy.")
        return "Healthy"
    except asyncio.TimeoutError:
        print("API #2 timed out")
        return "Timeout"

async def check_api_3():
    try:
        print("checking API #3...")
        async with asyncio.timeout(5):
            await asyncio.sleep(8)
        print("API #3 is healthy.")
        return "Healthy"
    except asyncio.TimeoutError:
        print("API #3 timed out")
        return "Timeout"


async def main():
    async with asyncio.TaskGroup() as tg:
        t1 = tg.create_task(check_api_1())
        t2 = tg.create_task(check_api_2())
        t3 = tg.create_task(check_api_3())

    results = {
        "API #1" : t1.result(),
        "API #2" : t2. result(),
        "API #3" : t3.result()
    }

    print("\nHealth check completed.\n")

    for api, status in results.items():
        print(f"{api} : {status}")


asyncio.run(main())