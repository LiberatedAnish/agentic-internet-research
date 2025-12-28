from dotenv import load_dotenv
load_dotenv()

from pydantic_ai import Agent, RunContext
from tools.web_search import web_search

agent = Agent(
    model="groq:llama-3.1-8b-instant",
    system_prompt=(
        "You are a research assistant. "
        "Use the provided tool to search the internet and summarize findings clearly."
    )
)

@agent.tool
def internet_search(ctx: RunContext, query: str) -> str:
    return web_search(query)

if __name__ == "__main__":
    result = agent.run_sync("latest trends in generative AI")
    print(result)



