import asyncio
import aiohttp

async def check_url(session, url):
    timeout = aiohttp.ClientTimeout(total=7)
    try:
        async with session.get(url, timeout=timeout) as response:
            data = response.status
            if data == 200:
                print("Status 200, API is healthy.")
            elif data == 404:
                print("Status 404, API returned an error.")
            else:
                print("API returned an error.")
    except TimeoutError:
        print("Request took too long")
    except aiohttp.ClientError as e:
        print("HTTP/Network issue", e)


async def main():
    async with aiohttp.ClientSession() as session:
        await asyncio.gather(
            check_url(session, url="https://jsonplaceholder.typicode.com/posts/1"),
            check_url(session, url="https://jsonplaceholder.typicode.com/posts/2"),
            check_url(session, url="https://jsonplaceholder.typicode.com/invalid-endpoint"),
            check_url(session, url="https://jsonplaceholder.typicode.com/users/1")
        )

asyncio.run(main())



