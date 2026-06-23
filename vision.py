import ollama
from PIL import Image
from pathlib import Path
import tempfile

def analyze_image(image_path, claim, claim_object):

    img = Image.open(image_path)

    temp = tempfile.NamedTemporaryFile(suffix=".jpg", delete=False)
    img.convert("RGB").save(temp.name)

    prompt = f"""
Analyze this insurance claim.

Object: {claim_object}
Claim: {claim}

Return ONLY JSON:
{{
"issue_type":"",
"object_part":"",
"severity":"",
"claim_status":"",
"risk_flags":"",
"justification":""
}}
"""

    response = ollama.chat(
        model="llava",
        messages=[
            {
                "role": "user",
                "content": prompt,
                "images": [temp.name]
            }
        ]
    )

    return response["message"]["content"]