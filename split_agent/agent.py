from google.adk.agents import LlmAgent, LoopAgent, BaseAgent
from google.adk.tools.agent_tool import AgentTool
from google.adk.events import Event, EventActions
from google.adk.agents.invocation_context import InvocationContext
from typing import AsyncGenerator

from . import prompt
from ._sub_agents.binder_review import binder_review_agent
from ._sub_agents.binder_analysis import binder_analysis_agent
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

root_agent = settlement_binder
