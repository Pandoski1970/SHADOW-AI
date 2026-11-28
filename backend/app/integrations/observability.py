"""Optional Langfuse tracing that never blocks an investigation task."""
import os
from contextlib import contextmanager

@contextmanager
def trace(name: str, metadata: dict):
    if os.getenv("LANGFUSE_PUBLIC_KEY") and os.getenv("LANGFUSE_SECRET_KEY"):
        try:
            from langfuse import Langfuse
            client = Langfuse()
            with client.start_as_current_observation(name=name, metadata=metadata):
                yield
            return
        except Exception:
            pass
    yield
