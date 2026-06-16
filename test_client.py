from langgraph_sdk import get_client
import asyncio

client = get_client(url="http://localhost:2024")

async def main():
    # Start the run (it will pause at human_approval)
    thread = await client.threads.create()
    run = await client.runs.create(
        thread["thread_id"],
        "agent",
        input={"question": "What is LangGraph?"}
    )

    print("Run started. Waiting for human input...\n")

    # In a real app, you would wait for human input here
    # For now, we'll just resume with approval

    # Resume with human approval
    resumed_run = await client.runs.create(
        thread["thread_id"],
        "agent",
        input={"approved": True}   # Change to False to reject
    )

    print("Final output:")
    print(resumed_run)

if __name__ == "__main__":
    asyncio.run(main())
