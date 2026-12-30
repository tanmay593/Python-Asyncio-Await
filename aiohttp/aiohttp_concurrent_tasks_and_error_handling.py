import asyncio
import aiohttp

async def fetch_data(session, url):

    try:
        timeout = aiohttp.ClientTimeout(total=5)

        async with session.get(url, timeout=timeout) as response:

            response.raise_for_status()

            return await response.json()

    except asyncio.TimeoutError:
        print("Request timed out")

    except aiohttp.ClientResponseError as e:
        print("HTTP error:", e.status)

    except aiohttp.ClientError as e:
        print("Network error:", e)

    return None


async def main():
    url = "https://jsonplaceholder.typicode.com/posts/1"
    async with aiohttp.ClientSession() as session:

        result = await asyncio.gather(
            fetch_data(session, url)
        )

        print(result)

asyncio.run(main())