from google.adk.agents import LlmAgent
from google.adk.tools import google_search
from split_agent.config import ClassificationResult
from google.genai import types
from . import prompt
from google.adk.tools import load_artifacts
from google.adk.tools.tool_context import ToolContext

MODEL = "gemini-2.5-flash"

async def process_latest_binder(tool_context: ToolContext):
    """Loads the latest binder artifact and processes its data."""
    filename = "structured_binder.txt"
    try:
        # Load the latest version
        report_artifact = await tool_context.load_artifact(filename=filename)

        if report_artifact and report_artifact.inline_data:
            print(f"Successfully loaded latest Python artifact '{filename}'.")
            print(f"MIME Type: {report_artifact.inline_data.mime_type}")
            # Process the report_artifact.inline_data.data (bytes)
            pdf_data = report_artifact.inline_data.data
            print(f"Report size: {len(pdf_data)} bytes.")
            return pdf_data
        else:
            print(f"Python artifact '{filename}' not found.")

    except ValueError as e:
        print(f"Error loading Python artifact: {e}. Is ArtifactService configured?")
    except Exception as e:
        # Handle potential storage errors
        print(f"An unexpected error occurred during Python artifact load: {e}")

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
    tools = [process_latest_binder]
)

