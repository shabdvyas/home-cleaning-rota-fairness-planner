"""Cleaning rota fairness planner."""
TASKS=[("Kitchen deep clean",5),("Bathrooms",5),("Mopping",4),("Dusting",2),
("Laundry",3),("Balcony & plants",2),("Fridge cleanout",3),("Bins & recycling",1),
("Windows",3),("Bed linen change",2)]
def assign(members,week=1):
    # rotate task order weekly, greedy assign to least-loaded available member
    tasks=TASKS[week%len(TASKS):]+TASKS[:week%len(TASKS)]
    load={m:0 for m in members}; plan={m:[] for m in members}
    for name,pts in sorted(tasks,key=lambda t:-t[1]):
        m=min(members,key=lambda x:load[x]); plan[m].append((name,pts)); load[m]+=pts
    return plan,load
def main():
    members=["Mummy","Papa","Shabd","Didi"]
    for week in (1,2):
        plan,load=assign(members,week)
        print(f"\nWeek {week}:")
        for m in members: print(f"  {m:<7} {load[m]:>2} pts: {', '.join(t for t,_ in plan[m])}")
        spread=max(load.values())-min(load.values())
        print(f"  Fairness spread: {spread} pts ({'fair' if spread<=2 else 'rebalance'})")
if __name__=="__main__": main()
