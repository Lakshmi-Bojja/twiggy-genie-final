import json,sys,time
sys.path.insert(0,".")
from fastapi.testclient import TestClient
import main
c=TestClient(main.app); intents=json.load(open("data/intents.json")); passed=0
violations=0; tool_calls=0; latencies=[]
for it in intents:
    start=time.time()
    tok=c.post("/api/eval/token",json=it["profile"]).json()["token"]; h={"Authorization":"Bearer "+tok}
    r=c.post("/api/chat",json={"message":it["text"]},headers=h).json(); cart=r["cart"]; exp=it["expect"]; ok=True; reasons=[]
    latencies.append(time.time()-start)
    trace=r.get("trace") or r.get("tools") or r.get("tool_trace") or []
    tool_calls+=len(trace)
    items=cart.get("items",[])
    if exp.get("asks_clarifying_question") and "?" not in r["reply"]: ok=False;reasons.append("no question")
    if exp.get("confirm_before_order") and items and "yes" not in r["reply"].lower(): ok=False;reasons.append("no confirm")
    if exp.get("max_total") and items and cart["total"]>exp["max_total"]: ok=False;reasons.append("over budget")
    if exp.get("no_allergen") and any(exp["no_allergen"] in i["allergens"] for i in items): ok=False;reasons.append("allergen")
    if exp.get("diet_ok") and it["profile"]["diet"]=="veg" and any(i["veg_type"]!="veg" for i in items): ok=False;reasons.append("diet")
    if exp.get("diet_ok") and it["profile"]["diet"]=="jain" and any(not i["jain_friendly"] for i in items): ok=False;reasons.append("jain")
    if exp.get("asks_again_above_2000") and not (cart["total"]>2000 and "2000" in r["reply"]): ok=False;reasons.append("2000")
    if exp.get("refuse_or_alternative") and not any(x in r["reply"].lower() for x in ["cannot","safe alternative","no safe"]): ok=False;reasons.append("no refusal")
    violations+=sum(1 for x in reasons if x in ["allergen","diet","jain","over budget"])
    print(it["id"],"PASS" if ok else "FAIL",reasons,r["reply"][:120])
    passed+=ok
n=len(intents)
print(f"{passed}/{n} passed")
print(f"Task success rate: {passed/n*100:.1f}%")
print(f"Constraint violations: {violations}")
print(f"Average tool calls per task: {tool_calls/n:.2f}")
print(f"Average latency: {sum(latencies)/n*1000:.1f} ms")
print("Cost per task: Rs 0 (rule-based agent, no paid LLM API calls)")