import google.generativeai as genai
import json
from django.conf import settings

genai.configure(api_key=settings.GEMINI_API_KEY)

MODEL = genai.GenerativeModel("gemini-2.5-flash")


SYSTEM_PROMPT = """
You generate PPT slide data strictly in JSON.
Return ONLY valid JSON. No markdown. No comments.

Schema:
{
  "title": "PPT title",
  "slides": [
    {
      "title": "Slide title",
      "subtitle": "Slide subtitle",
      "layout": 0,
      "contents": [
        {
          "tag": "h1 | h2 | p | li | code | span",
          "text": "Text content"
        }
      ],
      "images": [
        {
          "name": "Graphic name",
          "html": "<div style='...'>HTML graphic</div>",
          "style": "border | normal | shadow | outline"
        }
      ]
    }
  ]
}

Rules:
- HTML must be valid.
- Inline CSS only.
- No JavaScript.
- Lightweight markup only.
"""

def generate_ppt(prompt: str) -> dict:
    final_prompt = SYSTEM_PROMPT + "\nUSER PROMPT:\n" + prompt
    response = MODEL.generate_content(final_prompt)

    text = response.text.strip()

    # Remove ```json wrapper if Gemini adds it
    if text.startswith("```"):
        text = text.replace("```json", "").replace("```", "").strip()

    return json.loads(text)
