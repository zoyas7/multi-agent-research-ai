from langchain.tools import tool
from duckduckgo_search import DDGS
from bs4 import BeautifulSoup
import requests
import re


@tool
def web_search(query: str) -> str:
    """
    Search web for latest information.
    """

    results = DDGS().text(query, max_results=5)

    output = []

    for r in results:

        output.append(
            f"""
Title: {r['title']}
URL: {r['href']}
Snippet: {r['body']}
"""
        )

    return "\n-----------------\n".join(output)


@tool
def scrape_url(url: str) -> str:
    """
    Scrape content from URL.
    """

    try:

        response = requests.get(
            url,
            timeout=10,
            headers={"User-Agent": "Mozilla/5.0"}
        )

        soup = BeautifulSoup(response.text, "html.parser")

        for tag in soup(["script", "style", "nav", "footer"]):
            tag.decompose()

        text = soup.get_text(separator=" ", strip=True)

        return text[:4000]

    except Exception as e:
        return f"Error scraping URL: {str(e)}"


def extract_urls(text):

    urls = re.findall(r'https?://\S+', text)

    return urls