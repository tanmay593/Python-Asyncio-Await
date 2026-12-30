import aiohttp
import asyncio
import time

async def fetch_user(session, user_id):
    url = f"https://jsonplaceholder.typicode.com/users/{user_id}"
    timeout = aiohttp.ClientTimeout(total=2)
    try:
        async with session.get(url,timeout=timeout) as response:
            response.raise_for_status()
            data = await response.json()
            return data
    except TimeoutError:
        print("Request timed out.")
    except aiohttp.ClientError as e:
        print("HTTP/Network Error.")



async def main():
    async with aiohttp.ClientSession() as session:
        start = time.time()
        results = await asyncio.gather(
            fetch_user(session, 1),
            fetch_user(session, 2),
            fetch_user(session, 3)
        )
        end = time.time()

    for info in results:
        print(info['name'],"\n", info['email'],"\n", info['company'])
    print("Time taken: ", end - start)

asyncio.run(main())