import asyncio
import aiohttp

async def fetch_post(session, post_id):
    url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"
    timeout = aiohttp.ClientTimeout(total=5)

    try:
        async with session.get(url, timeout=timeout) as response:
            data = await response.json()
            return data
    except TimeoutError:
        print("Request took too long.")
    except aiohttp.ClientError as e:
        print("HTTP/network errors")



async def main():
    async with aiohttp.ClientSession() as session:
        result = await asyncio.gather(
            fetch_post(session, 1),
            fetch_post(session, 2),
            fetch_post(session, 3)
        )

    for i in result:
        print("POST ID: ", i['id'])
        print("TITLE: ", i['title'])
        print("BODY: ", i['body'])
        print("USER ID: ", i['userId'])
        print("-"*30)

asyncio.run(main())