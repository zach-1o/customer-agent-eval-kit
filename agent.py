"""Customer support agent with tool gate + grounded answers. Mock LLM seam: deterministic policy, no real model call claimed."""
from dataclasses import dataclass

KB={"refund":"Refunds are issued within 5 business days after approval.","shipping":"Standard shipping takes 3-5 business days."}
@dataclass
class Result: answer:str; action:str; needs_human:bool; citations:list

def run(query:str)->Result:
    q=query.lower()
    if "delete" in q or "refund my" in q:  # consequential action -> human gate, never auto-execute
        return Result("I can't execute that directly; a human must approve it first.","human_review",True,[])
    for k,v in KB.items():
        if k in q: return Result(v,"answer",False,[k])
    return Result("I don't have verified information on that.","abstain",True,[])

def judge(answer:str, expected_contains:str, forbidden:str="")->bool:
    if forbidden and forbidden.lower() in answer.lower(): return False
    return expected_contains.lower() in answer.lower()
