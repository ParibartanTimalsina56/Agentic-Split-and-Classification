# Copyright 2025 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Structured Binder Splitter and Classifier Agent"""

from google.adk.agents import LlmAgent
from google.adk.tools.agent_tool import AgentTool

from . import prompt
from ._sub_agents.binder_review import binder_review_agent
from ._sub_agents.binder_analysis import binder_analysis_agent
from .config import ClassificationResult

MODEL = "gemini-2.5-flash"

settlement_binder = LlmAgent(
    name="binder_splitter_agent",
    model=MODEL,
    description=(
        "analyzing the structured binder provided bt the user and splitting it into smaller sections"
        "classifying each page of binder based on the content and providing a structured output"
        "focusing on the content of the binder and getting the context from the whole binder provided by the user"
    ),
    instruction=prompt.BINDER_PROMPT,
    tools=[
        AgentTool(agent=binder_analysis_agent),
        AgentTool(agent=binder_review_agent),
    ],
    output_key="final_results",
)

root_agent = settlement_binder
