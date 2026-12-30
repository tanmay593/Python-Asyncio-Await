import asyncio
import aiohttp

async def fetch_post(session, post_id):

    url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"    #url

    async with session.get(url) as response:         #get request for getting response

        response.raise_for_status()          #if server returns unsuccessful HTTP status, this would raise an exception

        data = await response.json()         #storing the fetched data json in 'data'.

        print(f"Post {post_id} fetched")

        return data


async def main():

    async with aiohttp.ClientSession() as session:     #session creation is done in main function to create a a single session for multiple concurrent tasks rather than one session indivisual for each concurrent task reducing unneccessery overhead.

        results = await asyncio.gather(
            fetch_post(session, 1),
            fetch_post(session, 2),
            fetch_post(session, 3)
        )

        for post in results:                  #iterate through the posts fetched.
            print(post["title"])              #print only the title of the posts.


asyncio.run(main())
