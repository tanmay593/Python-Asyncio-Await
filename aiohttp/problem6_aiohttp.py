import asyncio
import aiohttp


async def fetch_post(session, semaphore, post_id):
    url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"
    timeout = aiohttp.ClientTimeout(total=5)

    try:
        async with semaphore:
            print(f"Request {post_id} started...")

            async with session.get(url, timeout=timeout) as response:
                response.raise_for_status()
                data = await response.json()

            print(f"Request {post_id} finished.")
            return data
    except TimeoutError:
        print("Request took too long.")
    except aiohttp.ClientError as e:
        print("HTTP/Network error", e)


async def main():
    semaphore = asyncio.Semaphore(3)
    async with aiohttp.ClientSession() as session:

        results = await asyncio.gather(
            *(fetch_post(session, semaphore, post_id)
              for post_id in range(1, 11))
        )


    for post in results:
        if  post is None:
            print("PostID:", post['id'])
            print("Title", post['title'])
            print("-"*40)

            
asyncio.run(main())

