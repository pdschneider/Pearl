# src/managers/tools.py
import re
import logging
import secrets
import string
import requests
import urllib.parse


def generate_password(length=16):
    """This function generates a unique password using secrets."""
    try:
        possible_characters = string.ascii_letters + string.digits + "!@#$%^&*()-_=+"
        password = ''.join(secrets.choice(possible_characters) for _ in range(int(length)))
    except Exception as e:
        logging.error(f"Unable to generate password due to: {e}")
        password = f"Error: {e}"
    return password


PASSWORD_TOOL_SCHEMA = {
    "type": "function",
    "function": {
        "name": "generate_password",
        "description": "Generates a random secure password.",
        "parameters": {
            "type": "object",
            "properties": {
                "length": {"type": "integer", "description": "Length of the password in characters."}
            },
            "required": []
        }
    }
}


def _strip_html(html):
    """Crude HTML->text. Good enough to test, not for production."""
    import html as _html
    html = re.sub(r"<style[^>]*>.*?</style>", " ", html, flags=re.DOTALL)
    html = re.sub(r"<script[^>]*>.*?</script>", " ", html, flags=re.DOTALL)
    text = re.sub(r"<[^>]+>", " ", html)
    text = _html.unescape(text)
    # Drop [ edit | edit source ] markers
    text = re.sub(r"\[\s*edit\s*\|\s*edit source\s*\]", " ", text)
    # Drop numeric citation markers like [ 8 ] [ 12 ] and [ citation needed ]
    text = re.sub(r"\[\s*\d+\s*\]", " ", text)
    text = re.sub(r"\[\s*citation needed\s*\]", " ", text)
    return re.sub(r"\s+", " ", text).strip()

def search_wikipedia(globs, query):
    """Search Wikipedia and return a short plain-text extract."""
    try:
        encoded = urllib.parse.quote(query)
        headers = {"User-Agent": f"Pearl/{globs.current_version} (https://github.com/pdschneider/Pearl)"}

        # Scale extract length to available context
        if globs.context_length >= 32768:
            sentences = 10
        elif globs.context_length >= 8192:
            sentences = 8
        else:
            sentences = 4

        # Step 1: find the best-matching article title
        search = requests.get(
            f"https://en.wikipedia.org/w/api.php?action=query&list=search"
            f"&srsearch={encoded}&srlimit=3&formatversion=2&format=json",
            headers=headers, timeout=10)
        hits = search.json().get("query", {}).get("search", [])
        if not hits:
            return f"No Wikipedia article found for '{query}'."

        title = hits[0]["title"]

        # Step 2a: large context -> full article via Parse API
        if globs.context_length >= 65536:
            parse = requests.get(
                f"https://en.wikipedia.org/w/api.php?action=parse"
                f"&page={urllib.parse.quote(title)}&prop=text&formatversion=2&format=json",
                headers=headers, timeout=10)
            parsed = parse.json().get("parse", {})
            pageid = parsed.get("pageid")
            text = _strip_html(parsed.get("text", ""))
        # Step 2b: normal context -> lead extract only
        else:
            extract = requests.get(
                f"https://en.wikipedia.org/w/api.php?action=query&prop=extracts"
                f"&exsentences={sentences}&exlimit=1&explaintext=1&formatversion=2&format=json"
                f"&titles={urllib.parse.quote(title)}",
                headers=headers, timeout=10)
            pages = extract.json().get("query", {}).get("pages", [])
            pageid = pages[0]["pageid"] if pages else None
            text = pages[0].get("extract", "") if pages else ""
        if not text:
            return f"Wikipedia article '{title}' exists but has no extract."

        text = text[:8000]
        logging.debug(f"Wikipedia FULL ({len(text)} chars): {text}")
        return f"{title}\n{text}\nSource: https://en.wikipedia.org/?curid={pageid}"
    except Exception as e:
        logging.error(f"Wikipedia lookup failed for '{query}': {e}")
        return f"Wikipedia lookup failed: {e}"


WIKIPEDIA_TOOL_SCHEMA = {
    "type": "function",
    "function": {
        "name": "search_wikipedia",
        "description": "Search Wikipedia and return a short summary of the best-matching article. Use whenever factual information is asked for.",
        "parameters": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Search terms, e.g. 'Earth' or 'Legend of Zelda'."}
            },
            "required": ["query"]
        }
    }
}
