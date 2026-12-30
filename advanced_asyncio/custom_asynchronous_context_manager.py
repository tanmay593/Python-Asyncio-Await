import asyncio

'''
Imagine we're building a simple database connection manager.
We'll simulate connecting to a database and closing that connection.
'''

class Database():
    async def __aenter__(self):
        print("Entering the database.")
        await asyncio.sleep(3)
        print("Databse connected.")

        return self

    async def __aexit__(self, exc_type, exc, tb):
        print("Closing database connection.")
        await asyncio.sleep(2)
        print("Database closed successfully.")

async def main():
    async with Database() as db:
        print("Performing database operations.")

asyncio.run(main())