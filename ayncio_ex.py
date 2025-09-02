import asyncio

# A simple async function
async def say_hello():
    print("Hello")
    await asyncio.sleep(1)  # Simulates some asynchronous work
    print("World!")

# Another async function
async def say_goodbye():
    print("Goodbye")
    await asyncio.sleep(2)
    print("Everyone!")

# Main async function
async def main():
    print("Starting tasks...")
    
    # Run tasks sequentially
    await say_hello()
    await say_goodbye()
    
    print("Sequential tasks done.\n")
    
    # Run tasks concurrently
    print("Running tasks concurrently...")
    await asyncio.gather(
        say_hello(),
        say_goodbye()
    )
    print("Concurrent tasks done.")

# Run the main async function
asyncio.run(main())
