import sys
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable, Iterator, List, Optional

_REPO_ROOT = Path(__file__).resolve().parents[2]
if str(_REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(_REPO_ROOT))

from agno.agent import (
    Agent,
    RunCompletedEvent,
    RunContentEvent,
    RunErrorEvent,
    RunOutputEvent,
    ToolCallCompletedEvent,
    ToolCallStartedEvent,
)
from agno.models.ollama import Ollama
from agno.run.agent import IntermediateRunContentEvent
from agno.tools.hackernews import HackerNewsTools

from settings import DEFAULT_MODEL

agent = Agent(
    model=Ollama(id=DEFAULT_MODEL),
    tools=[HackerNewsTools()],
    instructions="Write a report on the topic. Output only the report.",
    markdown=True,
)


@dataclass
class ProductionRunResult:
    """Filled while draining a streaming `agent.run(..., stream=True)` iterator."""

    text: str = ""
    completed: bool = False
    error: Optional[str] = None
    tool_names_started: List[str] = field(default_factory=list)
    tool_names_completed: List[str] = field(default_factory=list)


@dataclass
class ProductionStreamHandler:
    """Dispatch stream events with typed Agno event classes (production-friendly)."""

    on_content_delta: Optional[Callable[[str], None]] = None
    on_tool_started: Optional[Callable[[ToolCallStartedEvent], None]] = None
    on_tool_completed: Optional[Callable[[ToolCallCompletedEvent], None]] = None
    on_run_completed: Optional[Callable[[RunCompletedEvent], None]] = None
    on_run_error: Optional[Callable[[RunErrorEvent], None]] = None

    def consume(self, stream: Iterator[RunOutputEvent]) -> ProductionRunResult:
        result = ProductionRunResult()
        for chunk in stream:
            if isinstance(chunk, (RunContentEvent, IntermediateRunContentEvent)):
                delta = chunk.content
                if delta is not None:
                    piece = delta if isinstance(delta, str) else str(delta)
                    result.text += piece
                    if self.on_content_delta:
                        self.on_content_delta(piece)
            elif isinstance(chunk, ToolCallStartedEvent):
                name = chunk.tool.tool_name if chunk.tool else None
                if name:
                    result.tool_names_started.append(name)
                if self.on_tool_started:
                    self.on_tool_started(chunk)
            elif isinstance(chunk, ToolCallCompletedEvent):
                name = chunk.tool.tool_name if chunk.tool else None
                if name:
                    result.tool_names_completed.append(name)
                if self.on_tool_completed:
                    self.on_tool_completed(chunk)
            elif isinstance(chunk, RunCompletedEvent):
                result.completed = True
                if self.on_run_completed:
                    self.on_run_completed(chunk)
            elif isinstance(chunk, RunErrorEvent):
                result.error = chunk.content or chunk.error_type or "RunError"
                if self.on_run_error:
                    self.on_run_error(chunk)
        return result


def development_call_method():
    agent.print_response("Trending startups and products.", stream=True)


def production_call_method() -> ProductionRunResult:
    stream = agent.run("Trending products", stream=True)
    handler = ProductionStreamHandler(
        on_content_delta=lambda s: print(s, end="", flush=True),
    )
    result = handler.consume(stream)
    print()
    return result


if __name__ == "__main__":
    print("Development call method:")
    development_call_method()
    time.sleep(5)  # wait for the stream to finish
    print("Production call method:")
    out = production_call_method()
    print("---")
    print(f"completed={out.completed} error={out.error!r} tools={out.tool_names_started!r}")
