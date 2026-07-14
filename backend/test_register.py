import asyncio
from app.api.v1.auth import register
from app.schemas.users import UserCreate
from app.database.session import AsyncSessionLocal

async def test():
    async with AsyncSessionLocal() as db:
        user = UserCreate(email='test3@test.com', password='pwd', full_name='name')
        try:
            await register(user, db)
            print("Register successful")
        except Exception as e:
            import traceback
            traceback.print_exc()

asyncio.run(test())
