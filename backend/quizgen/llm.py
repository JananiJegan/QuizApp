import os
import json
import google.generativeai as genai

# This module provides generate_quiz_from_text(text, title, num_qs=6)
# It uses the google-generativeai SDK (Gemini) to produce structured JSON.
# Ensure GEMINI_API_KEY is set in environment or .env (loaded by settings).

def _build_prompt(text, title, num_qs):
    prompt = f'''
You are a helpful, precise quiz generator. Given the following Wikipedia article text and title, create {num_qs} multiple-choice questions (answerable from the text).
Return a JSON object exactly in this format:

{{ 
  "quiz": [
    {{
      "question": "<question text>",
      "options": ["optA","optB","optC","optD"],
      "answer": "<exact option text that is correct>",
      "explanation": "<brief explanation showing where the answer comes from>",
      "difficulty": "<easy|medium|hard>"
    }}
  ],
  "related_topics": ["topic1","topic2","topic3"]
}}

Article title: {title}

Article Text:
"""
{text}
"""

Requirements:
- Produce {num_qs} questions.
- Each question must have exactly 4 options.
- Make options plausible and non-repetitive.
- Keep explanations concise (max 50 words).
- Difficulties should be distributed across easy/medium/hard.
- Return valid JSON and avoid extra commentary.
'''
    return prompt

def generate_quiz_from_text(text, title='', num_qs=6):
    api_key = os.getenv('GEMINI_API_KEY')
    if not api_key:
        # Fallback mock for local testing
        return {
            "quiz": [
                {
                    "question": "Sample question: Where did the subject study?",
                    "options": ["Harvard University","Cambridge University","Oxford University","Princeton University"],
                    "answer": "Cambridge University",
                    "explanation": "Mentioned in the early life section.",
                    "difficulty":"easy"
                }
            ],
            "related_topics": ["Sample topic A","Sample topic B"]
        }

    genai.configure(api_key=api_key)
    # Create model instance. "gemini-1.5-flash" is a common choice; change if needed.
    model = genai.GenerativeModel("gemini-1.5-flash")
    prompt = _build_prompt(text, title, num_qs)
    try:
        resp = model.generate_content(prompt)
        out = resp.text if hasattr(resp, 'text') else str(resp)
        # Try to parse JSON from output
        try:
            parsed = json.loads(out)
            return parsed
        except Exception:
            import re
            m = re.search(r'(\{.*\})', out, flags=re.DOTALL)
            if m:
                try:
                    return json.loads(m.group(1))
                except Exception:
                    pass
    except Exception as e:
        # In case of API errors, return empty structure with error info
        return {"quiz": [], "related_topics": [], "error": str(e)}

    return {"quiz": [], "related_topics": []}
