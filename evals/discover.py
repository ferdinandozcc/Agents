"""Find every agent in the repository and load it."""
import importlib.util
import inspect
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATEGORIES = ["data", "engineering", "marketing", "operations", "personal", "product", "sales"]


def agent_paths():
    return sorted(p for c in CATEGORIES for p in (ROOT / c).glob("*/agent.py"))


def load(path):
    """Return (module, agent class) for an agent.py file."""
    sys.path.insert(0, str(ROOT))
    os.environ.setdefault("ANTHROPIC_API_KEY", "test-key")
    from shared.base_agent import BaseAgent
    path = Path(path).resolve()
    name = "agent_" + "_".join(path.relative_to(ROOT).parts[:-1])
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise ImportError(f"cannot load agent from {path}")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    classes = [c for _, c in inspect.getmembers(mod, inspect.isclass)
               if issubclass(c, BaseAgent) and c is not BaseAgent and c.__module__ == mod.__name__]
    return mod, (classes[0] if classes else None)


def description(mod):
    """The one-line description from the module docstring, e.g. 'collects updates and drafts status reports'."""
    lines = [l.strip() for l in (mod.__doc__ or "").splitlines() if l.strip()]
    line = lines[1] if len(lines) > 1 else (lines[0] if lines else "")
    return line.split("—", 1)[-1].strip() if "—" in line else line
