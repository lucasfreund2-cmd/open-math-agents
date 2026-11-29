"""Exact torus sumset areas for a rational six-width profile; standard Python 3.9+."""
from fractions import Fraction as Q
from itertools import product, combinations, combinations_with_replacement

def det(a,b,c):
    return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])

def hull(points):
    pts=sorted(set(points))
    def chain(seq):
        out=[]
        for z in seq:
            while len(out)>1 and det(out[-2],out[-1],z)<=0:out.pop()
            out.append(z)
        return out[:-1]
    return chain(pts)+chain(reversed(pts))

def edges(p):
    return zip(p,p[1:]+p[:1])

def area(p):
    return abs(sum(a[0]*b[1]-a[1]*b[0] for a,b in edges(p)))/2

def between(x,y,t):return tuple(a+t*(b-a) for a,b in zip(x,y))

def clip(p,axis,sign,offset):
    out=[]
    for a,b in edges(p):
        u=sign*(a[axis]-offset);v=sign*(b[axis]-offset)
        if u>=0:out.append(a)
        if u*v<0:out.append(between(a,b,u/(u-v)))
    return out

def periodic_sums(pieces):
    polygons=[]
    for A,B in combinations_with_replacement(pieces,2):
        p=hull([(x+z,y+w) for (x,y),(z,w) in product(A,B)])
        for i,j in product(range(-2,3),repeat=2):
            z=[(x+i,y+j) for x,y in p]
            for ax,s,o in [(0,1,0),(0,-1,1),(1,1,0),(1,-1,1)]:
                z=clip(z,ax,s,o)
                if len(z)<3:break
            if len(z)>=3 and area(z)>0:polygons.append(z)
    return polygons

def union_area(polygons):
    cuts={Q(0),Q(1)}
    lines=[];per_polygon=[]
    for p in polygons:
        group=[]
        for a,b in edges(p):
            cuts.update((a[0],b[0]))
            if a[0]==b[0]:continue
            m=(b[1]-a[1])/(b[0]-a[0]);c=a[1]-m*a[0]
            group.append((min(a[0],b[0]),max(a[0],b[0]),m,c))
        lines.extend(group);per_polygon.append(group)
    for (l,r,m,c),(L,R,M,C) in combinations(set(lines),2):
        if m==M:continue
        x=(C-c)/(m-M)
        if max(l,L)<x<min(r,R):cuts.add(x)
    cuts=sorted(cuts);area_total=Q(0)
    for l,r in zip(cuts,cuts[1:]):
        x=(l+r)/2; intervals=[]
        for group in per_polygon:
            ys=[m*x+c for L,R,m,c in group if L<x<R]
            if ys:intervals.append((min(ys),max(ys)))
        end=Q(0);length=Q(0)
        for a,b in sorted(intervals):
            length+=max(Q(0),b-max(a,end));end=max(end,b)
        area_total+=(r-l)*length
    return area_total,len(cuts)-1

def profile(p,q,w):
    b=1/(2*p);h=(1-w)/(p+q);half=Q(1,2);fourth=Q(1,4)
    lower=[];positive=[];negative=[]
    for s in (Q(0),h,half):
        lower.extend([(s,-p*s/2),(s,min(w+q*s,1-p*s)/2)])
    for t in (Q(0),(2-p-w-q/2)/(p+q),(q/2-w)/(p+q),(1-q/2-w)/(p+q),b):
        u=1-2*p*t;v=min(1-2*w-2*q*t,1-w-q/2+(p-q)*t)
        P=min(u,2*w+q-1+2*q*t);M=min(v,p-1+2*p*t)
        positive.extend([(half+t,fourth-v/4),(half+t,fourth+P/4)])
        negative.extend([(half+t,-fourth-M/4),(half+t,-fourth+u/4)])
    H=hull([(2*b,half),(2*b,w+q*b),(2*h,1-p*h)])
    sheets=[hull([((1+s)/2,(a+j)/2) for s,a in H]) for j in (0,-1)]
    return [hull(z) for z in (lower,positive,negative)],H,sheets

if __name__=='__main__':
    for p,q,w in ((Q(69,56),Q(25,28),Q(3,28)),(Q(2416,1965),Q(1121,1257),Q(178159,1646670))):
        parts,H,sheets=profile(p,q,w)
        for label,ss in [('original',[]),('one upper sheet',sheets[:1]),('both upper sheets',sheets)]:
            result,n=union_area(periodic_sums(parts+ss));print(label,'uncovered',1-result,'slabs',n)
            assert 1-result==(area(H) if not ss else Q(0))
        print('two-sheet block area:',sum(map(area,parts+sheets)))
