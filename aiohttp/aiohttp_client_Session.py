import asyncio
import aiohttp
import time

async def fetch_data():

    async with aiohttp.ClientSession() as session:      #creates a http session

        async with session.get(                            #sending a get request
            "https://jsonplaceholder.typicode.com/posts/1"     #url
        ) as response:

            print("Status code:", response.status)

            data = await response.json()          #reading json data and storing it in 'data'

            print(data)           


async def main():
    start = time.time()
    await fetch_data()
    end = time.time()

    print("Total time taken:\n", end-start)


asyncio.run(main())