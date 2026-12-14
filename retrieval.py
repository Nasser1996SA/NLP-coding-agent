import re
import requests
from html.parser import HTMLParser
from functools import lru_cache


DOCS = {
    "strings": (
        "string text split join replace uppercase lowercase",
        "https://docs.python.org/3.11/library/stdtypes.html"
    ),
    "collections": (
        "counter frequency dictionary deque count occurrences",
        "https://docs.python.org/3.11/library/collections.html"
    ),
    "math": (
        "math square root factorial gcd lcm logarithm prime",
        "https://docs.python.org/3.11/library/math.html"
    ),
    "itertools": (
        "permutation combination product iterator combinations",
        "https://docs.python.org/3.11/library/itertools.html"
    ),
    "regex": (
        "regex pattern match regular expression",
        "https://docs.python.org/3.11/library/re.html"
    ),
    "statistics": (
        "mean median average variance statistics",
        "https://docs.python.org/3.11/library/statistics.html"
    ),
    "builtins": (
        "list sort sorted sum min max integer enumerate zip",
        "https://docs.python.org/3.11/library/functions.html"
    )
}


class DocParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []
        self.skip = 0

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style"):
            self.skip += 1

    def handle_endtag(self, tag):
        if tag in ("script", "style"):
            self.skip = max(0, self.skip - 1)

    def handle_data(self, data):
        if not self.skip and data.strip():
            self.parts.append(data.strip())


def words(text):
    return set(re.findall(r"[a-zA-Z]{3,}", text.lower()))


@lru_cache(maxsize=8)
def fetch(url):
    response = requests.get(url, timeout=15)
    response.raise_for_status()
    response.encoding = "utf-8"

    parser = DocParser()
    parser.feed(response.text)

    return " ".join(parser.parts)


def retrieve(task):
    query = words(task)

    ranked = sorted(
        DOCS.values(),
        key=lambda item: len(query & words(item[0])),
        reverse=True
    )

    keywords, url = ranked[0]

    if not query & words(keywords):
        return "", ""

    try:
        text = fetch(url)

        chunks = [
            text[i:i + 900]
            for i in range(0, len(text), 700)
        ]

        best = max(
            chunks,
            key=lambda chunk: len(query & words(chunk))
        )

        return best, url

    except requests.RequestException:
        return "", ""
