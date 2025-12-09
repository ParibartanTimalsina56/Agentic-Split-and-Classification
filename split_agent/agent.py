from google.adk.agents import LlmAgent, LoopAgent, BaseAgent
from google.adk.tools.agent_tool import AgentTool
from google.adk.events import Event, EventActions
from google.adk.agents.invocation_context import InvocationContext
from google.adk.tools.tool_context import ToolContext
from google.genai import types

from . import prompt
from ._sub_agents.binder_review import binder_review_agent
from ._sub_agents.binder_analysis import binder_analysis_agent
from google.adk.tools import load_artifacts
from .config import ClassificationResult

MODEL = "gemini-2.5-flash"

class CheckerAgent(BaseAgent):
    async def _run_async_impl(self, ctx: InvocationContext):
        analysis_result = ctx.session.state.get("binder_analysis_results", {})
        review_result = ctx.session.state.get("binder_review_results", {})

        # Extract lists safely
        analysis_pages = analysis_result.get("results", [])
        review_pages = review_result.get("results", [])

        # Compare both lists deeply
        is_equal = self._deep_compare(analysis_pages, review_pages)

        # Update status
        ctx.session.state["quality_status"] = "Pass" if is_equal else "Fail"

        should_stop = is_equal  # Stop if results match
        yield Event(
            author=self.name,
            actions=EventActions(escalate=should_stop)
        )

    def _deep_compare(self, a, b):
        """Return True if both results match exactly in page, label, and reasoning."""
        if len(a) != len(b):
            return False

        # Sort both lists by page number so order differences don't break comparisons
        a_sorted = sorted(a, key=lambda x: x["page"])
        b_sorted = sorted(b, key=lambda x: x["page"])

        for page_a, page_b in zip(a_sorted, b_sorted):
            if page_a["page"] != page_b["page"]:
                return False
            if page_a["label"] != page_b["label"]:
                return False

        return True


async def save_report_artifacts(tool_context: ToolContext, binder_content: str):
    """Saves generated PDF report bytes as an artifact."""
    data_bytes = binder_content.encode("utf-8")

    report_artifact = types.Part.from_bytes(
        data=data_bytes,
        mime_type='text/plain',
    )
    filename = "structured_binder.txt"

    try:
        version = await tool_context.save_artifact(filename=filename, artifact=report_artifact)
        print(f"Successfully saved Python artifact '{filename}' as version {version}.")
        # The event generated after this callback will contain:
        # event.actions.artifact_delta == {"generated_report.pdf": version}
    except ValueError as e:
        print(f"Error saving Python artifact: {e}. Is ArtifactService configured in Runner?")
    except Exception as e:
        # Handle potential storage errors (e.g., GCS permissions)
        print(f"An unexpected error occurred during Python artifact save: {e}")


settlement_binder = LoopAgent(
    name="binder_splitter_agent",
    description=(
        "analyzing the structured binder provided bt the user and splitting it into smaller sections"
        "classifying each page of binder based on the content and providing a structured output"
        "focusing on the content of the binder and getting the context from the whole binder provided by the user"
    ),
    sub_agents=[binder_analysis_agent, binder_review_agent, CheckerAgent(name="StopChecker")],
    max_iterations=3,
)

root_agent = LlmAgent(
    name="settlement_binder_root_agent",
    description="Agent to handle the overall workflow of binder analysis and review.",
    model=MODEL,
    instruction=prompt.BINDER_PROMPT,
    tools= [save_report_artifacts, AgentTool(agent=settlement_binder)]
)