import json
import os
import time
import re

from dotenv import load_dotenv
from google import genai

BATCH_ARTICLE_LIMIT = 3000
load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

MAX_ARTICLE_LENGTH = 5000

PROMPT = """
You are a startup funding intelligence analyst.

Extract ONLY the PRIMARY funding event being announced.

Ignore:
- historical funding rounds
- company funding history
- previous investments
- older fundraising events

Return ONLY JSON.

For funding articles:

[
    {{
        "startup_name": "",
        "funding_amount": "",
        "funding_stage": "",
        "investors": [],
        "valuation": "",
        "sector": "",
        "article_title": "",
        "source": "",
        "article_type": "funding_event",
        "article_category": ""
    }}
]

For non-funding articles: []

article_category values:
single_funding_event
multi_funding_roundup
analysis
fund_launch
opinion

Rules:

1. Return valid JSON only.
2. No markdown.
3. No explanations.
4. No notes.
5. No historical rounds.
6. if the funding amount is in Indian Rupees then just add INR as prefix not the rupee symbol.
7. Return [] if no funding event exists.

Article:

{article}
"""


def trim_article(article_content):
    if not article_content:
        return ""

    article_content = article_content.strip()

    return article_content[:BATCH_ARTICLE_LIMIT]


def extract_json(response_text):
    if not response_text:
        return []
    response_text = response_text.strip()
    try:
        return json.loads(response_text)
    except:
        pass
    match = re.search(r"\[.*\]", response_text, re.DOTALL)
    if match:
        try:
            return json.loads(match.group())
        except:
            pass
    return []


def extract_funding_event(article_content):
    article_content = trim_article(article_content)

    prompt = PROMPT.format(article=article_content)

    max_attempts = 3

    for attempt in range(max_attempts):

        try:

            response = (client.models.generate_content(model="gemini-2.5-flash", contents=prompt))

            events = extract_json(response.text)

            return events

        except Exception as e:

            error = str(e)

            if ("429" in error and (attempt < max_attempts - 1)):
                wait_time = (5 * (attempt + 1))

                print(f"Rate limited. "
                      f"Retrying in "
                      f"{wait_time}s...")

                time.sleep(wait_time)

                continue

            print(f"Gemini extraction failed: "
                  f"{e}")

            return []

    return []


def build_batch_prompt(articles):
    article_sections = []

    for index, article in enumerate(articles):
        content = trim_article(article.content)

        article_sections.append(f"""
ARTICLE_ID: {index}

TITLE:
{article.title}

CONTENT:
{content}
""")

    combined_articles = "\n\n".join(article_sections)

    return f"""
You are a startup funding intelligence analyst.

Analyze EACH article independently.

For each article:

1. Extract ONLY the PRIMARY funding event.
2. Ignore historical rounds.
3. Ignore previous investments.
4. Ignore company history.
5. Ignore old valuations.
6. if the funding amount is in Indian Rupees then just add INR as prefix not the rupee symbol

Return ONLY valid JSON.

Required format:

[
  {{
    "article_id": 0,
    "events": [
      {{
        "startup_name": "",
        "funding_amount": "",
        "funding_stage": "",
        "investors": [],
        "valuation": "",
        "sector": "",
        "article_title": "",
        "source": "",
        "article_type": "funding_event",
        "article_category": "single_funding_event"
      }}
    ]
  }}
]

Rules:

- ALWAYS return every ARTICLE_ID.
- If article contains no funding event:
  {{
    "article_id": X,
    "events": []
  }}

- Return JSON only.
- No markdown.
- No explanations.
- No notes.

Articles:

{combined_articles}
"""


def extract_batch_events(articles):
    prompt = build_batch_prompt(articles)
    max_attempts = 3

    for attempt in range(max_attempts):

        try:

            response = (client.models.generate_content(model="gemini-2.5-flash", contents=prompt))

            data = extract_json(response.text)

            if not isinstance(data, list):
                return []

            return data

        except Exception as e:

            error = str(e)

            if ("429" in error and attempt < max_attempts - 1):
                wait_time = (5 * (attempt + 1))

                print(f"Batch rate limited. "
                      f"Retrying in "
                      f"{wait_time}s...")

                time.sleep(wait_time)

                continue

            print(f"Batch extraction failed: "
                  f"{e}")

            return []

    return []
