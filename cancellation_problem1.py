import asyncio

async def file_1():
    try:
        print("Initializing download file 1")
        async with asyncio.timeout(6):
            await asyncio.sleep(2)
        print("Download complete file 1")
    except asyncio.TimeoutError:
        print("Download took too long")
        

async def file_2():
    try:
        print("Initializing download file 2")
        async with asyncio.timeout(6):
            await asyncio.sleep(5)
        print("Download complete file 2")
    except asyncio.TimeoutError:
        print("Download took too long")

async def file_3():
    try:
        print("Initializing download file 3")
        async with asyncio.timeout(6):
            await asyncio.sleep(8)
        print("Download complete file 3")
    except asyncio.TimeoutError:
        print("Download took too long")

async def main():

    async with asyncio.TaskGroup() as tg:
        tg.create_task(file_1())
        tg.create_task(file_2())
        tg.create_task(file_3())

    print("All tasks downloaded")


asyncio.run(main())