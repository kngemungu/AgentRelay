import pytest
from agentrelay.context import init_session, read_state, write_task_for, append_history, read_history

def test_context_flow(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    agents = [{"name": "claude-code"}, {"name": "codex"}]
    state = init_session("Test Goal", agents)
    
    assert state["goal"] == "Test Goal"
    assert state["current_agent"] == "claude-code"
    
    loaded = read_state()
    assert loaded["goal"] == "Test Goal"
    
    write_task_for("codex", "Do coding", "Some context")
    history_item = {"step": 1, "agent": "claude-code", "output": "done"}
    append_history(history_item)
    
    history = read_history()
    assert len(history) == 1
    assert history[0]["agent"] == "claude-code"
