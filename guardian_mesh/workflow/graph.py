from typing import TypedDict, Optional, Any, Dict

class AgentState(TypedDict):
    task: str
    worker_output: Optional[Dict[str, Any]]
    sentinel_feedback: Optional[str]
    is_valid: bool
    architect_patch: Optional[str]
    retry_count: int
    logs: list[str]
