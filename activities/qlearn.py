# Tabular Q-learning on the Lab 404 maze (5x5, walls, exit +10, wall -2, step -0.1), alpha=0.5, gamma=0.9, epsilon=0.1
import random
random.seed(404)
G=5; WALLS={(1,1),(2,3),(3,1)}; EXIT=(0,4); START=(4,0)
A={'↑':(-1,0),'↓':(1,0),'←':(0,-1),'→':(0,1)}
Q={((r,c),a):0.0 for r in range(G) for c in range(G) for a in A}
def step(s,a):
    r,c=s; dr,dc=A[a]; n=(r+dr,c+dc)
    if not(0<=n[0]<G and 0<=n[1]<G) or n in WALLS: return s,-2.0,False
    if n==EXIT: return n,10.0,True
    return n,-0.1,False
def best(s): return max(Q[(s,a)] for a in A)
def show(ep):
    print(f"after episode {ep}:  (best Q per square, X = wall, ★ = exit)")
    for r in range(G):
        row=[]
        for c in range(G):
            s=(r,c)
            if s in WALLS: row.append("   X  ")
            elif s==EXIT: row.append("   ★  ")
            else:
                v=best(s); a=max(A,key=lambda a:Q[(s,a)]) if v!=0 else ' '
                row.append(f"{v:5.1f}{a}")
        print("  "+" ".join(row))
for ep in range(1,301):
    s=START
    for t in range(200):
        a=random.choice(list(A)) if random.random()<0.1 else max(A,key=lambda a:(Q[(s,a)],random.random()))
        n,rw,done=step(s,a)
        Q[(s,a)]+=0.5*(rw+(0 if done else 0.9*best(n))-Q[(s,a)])
        s=n
        if done: break
    if ep in (1,300): show(ep); print()
