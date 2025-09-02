import httpx
import asyncio

BASE_URL = "http://127.0.0.1:5000/users"

# ---------------- CREATE ----------------
async def create_user(user_id, name, description):
    async with httpx.AsyncClient() as client:
        payload = {"name": name, "description": description}
        response = await client.post(f"{BASE_URL}/{user_id}", json=payload)
        print("CREATE:", response.status_code, response.json())

# ---------------- READ ----------------
async def read_user(user_id):
    async with httpx.AsyncClient() as client:
        response = await client.get(f"{BASE_URL}/{user_id}")
        print("READ:", response.status_code, response.json())

# ---------------- UPDATE (PUT) ----------------
async def update_user(user_id, name, description):
    async with httpx.AsyncClient() as client:
        payload = {"name": name, "description": description}
        response = await client.put(f"{BASE_URL}/{user_id}", json=payload)
        print("UPDATE (PUT):", response.status_code, response.json())

# ---------------- PATCH ----------------
async def patch_user(user_id, updates):
    async with httpx.AsyncClient() as client:
        response = await client.patch(f"{BASE_URL}/{user_id}", json=updates)
        print("PATCH:", response.status_code, response.json())

# ---------------- DELETE ----------------
async def delete_user(user_id):
    async with httpx.AsyncClient() as client:
        response = await client.delete(f"{BASE_URL}/{user_id}")
        print("DELETE:", response.status_code, response.json())

# ---------------- MAIN ----------------
async def main():
    await create_user(1, "Sai", "Hello, I am the first user")
    await read_user(1)
    await update_user(1, "Sai Updated", "Updated description")
    await patch_user(1, {"description": "Partially updated"})
    await read_user(1)
    await delete_user(1)
    await read_user(1)  # Should return 404

# Run the async main function
asyncio.run(main())
