import asyncio
import aiohttp

async def fetch_users(session, user_id):
    url = f"https://jsonplaceholder.typicode.com/users/{user_id}"
    timeout = aiohttp.ClientTimeout(total=5)

    try:
        async with session.get(url, timeout=timeout) as response:
            response.raise_for_status()
            data = await response.json()
            return data
    except TimeoutError:
        print("Request timed out.")
    except aiohttp.ClientError as e:
        print("HTTP/network error", e)
        

async def main():
    async with aiohttp.ClientSession() as session:
        result = await asyncio.gather(
            fetch_users(session, 1),
            fetch_users(session, 2),
            fetch_users(session, 3),
            fetch_users(session, 4),
            fetch_users(session, 5)
        )

    for i in result:
        if i is not None:
            print("Name: ", i['name'])
            print("Email: ", i['email'])
            print("City: ", i['address']['city'])
            print("Company: ", i['company']['name'])
            print("-"*30)

asyncio.run(main())    

    