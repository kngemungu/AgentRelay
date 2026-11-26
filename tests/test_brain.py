from agentrelay.brain import load_config, decide_next

def test_load_config():
    config = load_config()
    assert "agents" in config
    assert len(config["agents"]) > 0

def test_decide_next():
    config = load_config()
    state = {"current_agent": "claude-code", "step": 1}
    decision = decide_next(state, config, "Completed initial architecture design.")
    assert "next_agent" in decision
    assert "task_description" in decision
