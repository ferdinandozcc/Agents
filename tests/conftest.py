"""Every test gets its own switch file, so a developer's real ~/.agents/switch can neither stop the suite nor be changed by it."""
import pytest


@pytest.fixture(autouse=True)
def own_switch(tmp_path_factory, monkeypatch):
    monkeypatch.setenv("AGENT_SWITCH_FILE", str(tmp_path_factory.mktemp("switch") / "switch"))
    monkeypatch.delenv("AGENT_SWITCH", raising=False)
