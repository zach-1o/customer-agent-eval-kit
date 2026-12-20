from agent import run
def test_human_gate(): assert run("delete my account").needs_human
def test_abstain(): assert run("unknown thing").action=="abstain"
def test_grounded(): assert run("shipping?").citations==["shipping"]
