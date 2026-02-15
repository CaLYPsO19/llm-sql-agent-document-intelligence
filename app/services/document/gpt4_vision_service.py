import os
import base64
import json
from openai import OpenAI

client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

def image_to_base64(image_path: str) -> str:
    with open(image_path, "rb") as f:
        return base64.b64encode(f.read()).decode("utf-8")
    
import json
import re

def safe_json_parse(text: str) -> dict:
    """
    Extract JSON object from GPT response safely.
    Handles markdown ```json blocks.
    """
    match = re.search(r"\{.*\}", text, re.DOTALL)
    if not match:
        raise ValueError("No JSON object found in GPT response")
    return json.loads(match.group())

def extract_pan_with_gpt4(image_path: str) -> dict:
    print("Calling gpt4o vision----->")
    print("img path=====>", image_path)

    image_base64 = image_to_base64(image_path)

    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "text",
                        "text": (
                            "You are a document understanding system.\n"
                            "This image is an Indian PAN card.\n\n"
                            "Extract the following fields strictly:\n"
                            "- full_name\n"
                            "- father_name\n"
                            "- date_of_birth\n"
                            "- pan_number\n\n"
                            "Rules:\n"
                            "- Return ONLY valid JSON\n"
                            "- Use null if a field is missing\n"
                            "- Do NOT guess or hallucinate\n"
                        )
                    },
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:image/jpeg;base64,{image_base64}"
                        }
                    }
                ]
            }
        ],
        temperature=0
    )

    content = response.choices[0].message.content
    print("raw response---->")
    print(content)

    return safe_json_parse(content)


def extract_dl_with_gpt4(image_path: str) -> dict:
    image_base64 = image_to_base64(image_path)
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "text",
                        "text": (
                            "You are a document understanding system.\n"
                            "This image is an Indian Driving License card.\n\n"
                            "Extract the following fields strictly:\n"
                            "- full_name\n"
                            "- date_of_birth\n"
                            "- license_number\n"
                            "- validity_end\n"
                            "- issuing_authority\n\n"
                            "Rules:\n"
                            "- Return ONLY valid JSON\n"
                            "- Use null if a field is missing\n"
                            "- Do NOT guess or hallucinate\n"
                        )
                    },
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:image/jpeg;base64,{image_base64}"
                        }
                    }
                ]
            }
        ],
        temperature=0
    )

    content = response.choices[0].message.content
    print("raw response---->")
    print(content)

    return safe_json_parse(content)


def extract_aadhar_with_gpt4(image_path: str) -> dict:
        image_base64 = image_to_base64(image_path)
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {
                    "role": "user",
                    "content": [
                        {
                            "type": "text",
                            "text": (
                                "You are a document understanding system.\n"
                                "This image is an Indian Aadhar card.\n\n"
                                "Extract the following fields strictly:\n"
                                "- full_name\n"
                                "- guardian_name\n"
                                "- date_of_birth\n"
                                "- gender\n"
                                "- aadhar_number\n"
                                "- address\n"
                                "- mobile_number\n\n"
                                "Rules:\n"
                                "- Return ONLY valid JSON\n"
                                "- Use null if a field is missing\n"
                                "- Do NOT guess or hallucinate\n"
                            )
                        },
                        {
                            "type": "image_url",
                            "image_url": {
                                "url": f"data:image/jpeg;base64,{image_base64}"
                            }
                        }
                    ]
                }
            ],
            temperature=0
        )
        
        content = response.choices[0].message.content
        print("raw response---->")
        print(content)
        return safe_json_parse(content)