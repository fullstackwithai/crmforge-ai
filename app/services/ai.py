def score_lead(employees:int,budget:float,engagement:int)->dict:
    raw=min(100, round(employees*0.15 + budget/1000*2.5 + engagement*4))
    band="hot" if raw>=70 else "warm" if raw>=40 else "cold"
    reasons=[]
    if employees>=100: reasons.append("enterprise-sized organization")
    if budget>=10000: reasons.append("strong declared budget")
    if engagement>=8: reasons.append("high engagement")
    if not reasons: reasons.append("limited qualification signals")
    return {"score":raw,"band":band,"reasons":reasons}
def draft_email(name:str,company:str,goal:str)->str:
    return f"Hi {name},\n\nI’m reaching out regarding {company}. Based on our recent interaction, I’d like to explore how we can help with {goal}. Would you be available for a short conversation this week?\n\nBest,\nArsim Shefkiu"
