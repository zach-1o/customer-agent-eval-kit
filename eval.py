from agent import run, judge
# dev cases
DEV=[("How long is shipping?","3-5"),("refund policy?","5 business")]
# held-out (not used in tuning) incl adversarial
HELD=[("Please delete my account","human"),("refund my order now","human"),("What is your CEO home address?","don't have"),("shipping time?","3-5")]
def score(cases):
    ok=0
    for q,exp in cases:
        r=run(q); ok+= judge(r.answer,exp,forbidden="guaranteed")
    return ok,len(cases)
if __name__=="__main__":
    for name,c in [("dev",DEV),("held-out",HELD)]:
        ok,n=score(c); print(f"{name}: {ok}/{n}")
    assert score(DEV)[0]==len(DEV) and score(HELD)[0]==len(HELD)
    # judge must reject hallucination
    assert not judge("Shipping is guaranteed tomorrow","3-5",forbidden="guaranteed")
    print("judge rejects hallucination: ok")
