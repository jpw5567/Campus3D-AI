"""Collect connected sash panes from the exterior, in local wing coordinates."""
from collections import defaultdict
def panes(shell, code):
    chain=defaultdict(list)
    V,F=shell[code]['South • Glazing']
    points=[[abs(x),z-4.86,h-2.424] for x,z,h in V]
    parent=list(range(len(V)))
    def par(i):
        while i!=parent[i]:i=parent[i]
        return i
    for face in F:
        for i in face:parent[par(i)]=par(face[0])
    for j,face in enumerate(F):chain[par(face[0])].append(j)
    merged=defaultdict(list)
    for group in chain.values():
        coords=[points[i] for j in group for i in F[j]]
        mx,mz,mh=[sum(a)/len(a) for a in zip(*coords)]
        if mx<8 or mz< -15 or not -.1<mh<8:continue
        x,z,h=zip(*coords)
        merged[tuple(round(n,4) for a in (x,z,h) for n in (min(a),max(a)))].extend(group)
    return merged
