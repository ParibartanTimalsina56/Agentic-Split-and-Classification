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

"""Binder Analysis Agent for analyzing the context of binder and analyzing them."""

from google.adk.agents import LlmAgent
from google.adk.tools import google_search
from split_agent.config import ClassificationResult

from . import prompt

MODEL = "gemini-2.5-flash"

binder_analysis_agent = LlmAgent(
    model= MODEL,
    name="binder_analysis_agent",
    instruction=prompt.BINDER_ANALYSIS_PROMPT,
    output_key="binder_analysis_results",
    # FORCE JSON MODE AND SCHEMA
    output_schema=ClassificationResult,
)
