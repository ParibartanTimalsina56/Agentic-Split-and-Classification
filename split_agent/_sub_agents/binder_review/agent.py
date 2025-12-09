from google.adk.agents import LlmAgent
from split_agent.config import ClassificationResult
from google.genai import types
from . import prompt

MODEL = "gemini-2.5-pro"

binder_review_agent = LlmAgent(
    model=MODEL, 
    name="binder_review_agent",
    instruction=prompt.BINDER_REVIEW_PROMPT,
    output_key="binder_review_results",
    generate_content_config=types.GenerateContentConfig(
        temperature=0.02,
        presence_penalty=0.0,
        frequency_penalty=0.0,
        response_logprobs=False,
    ),
    output_schema=ClassificationResult
)
