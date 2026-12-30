import asyncio
import aiohttp

async def create_post(session, post_data):
    url = "https://jsonplaceholder.typicode.com/posts"
    timeout = aiohttp.ClientTimeout(total=5)

    try:
        async with session.post(url, json=post_data, timeout=timeout) as response:
            response.raise_for_status()
            data = await response.json()
            return data
    except TimeoutError:
        print("Request took too long.")
    except aiohttp.ClientError as e:
        print("HTTP/Network error", e)



async def main():
    posts = [
        {
            "title": "Learning Asyncio",
            "body": "Understanding concurrent programming",
            "userId": 1
        },
        {
            "title": "Learning Aiohttp",
            "body": "Making asynchronous HTTP requests",
            "userId": 2
        },
        {
            "title": "Learning APIs",
            "body": "Working with REST APIs",
            "userId": 3
        }
    ]

    async with aiohttp.ClientSession() as session:
            results = await asyncio.gather(
                *(create_post(session, post_data=post) for post in posts)
            )

    for data in results:
         if data is not None:
              print("PostID: ", data['id'])
              print("Title: ", data['title'])
              print("UserID: ", data['userId'])
              print("-"*40)

asyncio.run(main())
