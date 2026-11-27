"""Enumera la dinámica de estados con contacto por lado y regla B3/S23."""
from itertools import combinations
from math import ceil


def adjacencies(n):
    triangles=[{("V",i),("P",i),("P",(i-1)%n)} for i in range(n)]
    triangles += [{("P",0),("P",i),("P",i+1)} for i in range(1,n-1)]
    neighbors=[0]*len(triangles)
    for i,j in combinations(range(len(triangles)),2):
        if len(triangles[i]&triangles[j])==2:
            neighbors[i] |= 1<<j
            neighbors[j] |= 1<<i
    return neighbors


def step(mask,neighbors):
    out=0
    for i,adj in enumerate(neighbors):
        count=(mask&adj).bit_count()
        if count==3 or (count==2 and mask&(1<<i)):
            out|=1<<i
    return out


if __name__=="__main__":
    total=0
    for n in range(3,8):
        neighbors=adjacencies(n)
        assert [mask.bit_count() for mask in neighbors]==[1]*n+[3]*(n-2)
        worst=0
        for initial in range(1<<len(neighbors)):
            state=initial
            for t in range(2+ceil((n-2)/2)):
                if state==0:
                    worst=max(worst,t)
                    break
                state=step(state,neighbors)
            else:
                raise AssertionError((n,initial))
            total+=1
        assert worst==1+ceil((n-2)/2)
    print(total,"estados y tiempos máximos de extinción comprobados.")
