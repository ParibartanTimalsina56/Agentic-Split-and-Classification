from google.adk.agents import LlmAgent
from google.adk.tools import google_search
from split_agent.config import ClassificationResult
from google.genai import types
from . import prompt
from google.adk.tools import load_artifacts

MODEL = "gemini-2.5-flash"

binder_analysis_agent = LlmAgent(
    model= MODEL,
    name="binder_analysis_agent",
    instruction=prompt.BINDER_ANALYSIS_PROMPT,
    output_key="binder_analysis_results",
    generate_content_config=types.GenerateContentConfig(
        temperature=0.02,
        presence_penalty=0.0,
        frequency_penalty=0.0,
        response_logprobs=False,
    ),
    output_schema=ClassificationResult,
)

