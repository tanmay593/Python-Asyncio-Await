import asyncio
import aiohttp
import time

async def create_post(session):
    url = "https://jsonplaceholder.typicode.com/posts"
    try:
        timeout = aiohttp.ClientTimeout(total=0.5)     #adding a timeout if request doesnt come under this then timeout triggers
        new_post = {
            'title' : "learning asyncio",
            'body' : "learning aiohttp topic",    #new post json object
            'userId' : 1
        }

        async with session.post(url, json=new_post, timeout=timeout) as response:
            response.raise_for_status()
            data = await response.json()          #sending response to the url
            print(data)
    except asyncio.TimeoutError as e:
        print("Request timed out.")

    return None


async def main():
    async with aiohttp.ClientSession() as session:
        start = time.time()
        await asyncio.create_post(session)          #creating a task.
        end = time.time()

    print(f"Time taken: {end - start} seconds")

asyncio.run(main())
