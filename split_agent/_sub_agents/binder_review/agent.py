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

"""Binder Review Agent for reviewing the split and classified binder."""

from google.adk.agents import LlmAgent
from split_agent.config import ClassificationResult

from . import prompt

MODEL = "gemini-2.5-flash"

binder_review_agent = LlmAgent(
    model=MODEL, 
    name="binder_review_agent",
    instruction=prompt.BINDER_REVIEW_PROMPT,
    output_key="final_results",
    output_schema=ClassificationResult
)
