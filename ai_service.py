import os
from groq import Groq
from dotenv import load_dotenv
from pydantic import BaseModel, ConfigDict
from typing import Literal

load_dotenv()


class AnalysisResult(BaseModel):
    model_config = ConfigDict(extra="forbid")

    category: Literal[
        "shipping", "refund", "billing",
        "technical", "general"
    ]
    priority: Literal["low", "medium", "high"]
    language: str
    suggested_reply: str


def analyze_message(message: str):
    client = Groq(api_key=os.getenv("GROQ_API_KEY"))
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {
                "role": "system",
                "content": (
                    "Analyze the customer message. "
                    "Identify its category, priority, and language. "
                    "Generate a polite suggested reply in the "
                    "customer's language. Do not invent order details "
                    "or promise actions you cannot perform."
                )
            },
            {
                "role": "user",
                "content": message
            }
        ],
        response_format={
            "type": "json_schema",
            "json_schema": {
                "name": "customer_analysis",
                "strict": True,
                "schema": AnalysisResult.model_json_schema()
            }
        }
    )

    return AnalysisResult.model_validate_json(
        response.choices[0].message.content
    )