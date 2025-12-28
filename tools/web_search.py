import requests
from bs4 import BeautifulSoup

def web_search(query: str, max_results: int = 5) -> str:
    """
    Custom internet search tool.
    Fetches top results and extracts text snippets.
    """
    url = "https://duckduckgo.com/html/"
    params = {"q": query}

    response = requests.post(url, data=params, timeout=10)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    results = []

    for result in soup.select(".result__body")[:max_results]:
        title = result.select_one(".result__title").get_text(strip=True)
        snippet = result.select_one(".result__snippet")
        snippet_text = snippet.get_text(strip=True) if snippet else ""
        results.append(f"{title}: {snippet_text}")

    return "\n".join(results)

