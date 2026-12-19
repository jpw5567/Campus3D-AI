"""First-floor outer rooms in Old Main, Penn State plan sheets 3 and 4.

The side exits stay in their own vaulted vestibules. The openings visible
in the end offices line up with the corridor slots in foyer_wings. The two
basement sheets show other rooms and exits at another level, so the first
floor receives no stair, portico, or door inferred from those drawings.
The study aligns to the existing upper shell and pane spacing. The exact
leaf types, swing directions and dimensions remain estimates.
"""
from foyer_exits import END, shift
from foyer_wings import DOORS
from foyer_suite import partition_tools, THICK, N, S, R

L=25.43

def fit(g,wall,deck,stripes,bays,hinges):
    for s,side,group in [
        (1,-1,'East | plan 105'),(1,1,'East | plan 104'),
        (-1,-1,'West | plan 116'),(-1,1,'West | plan 117')]:
        g.group(group+' shell')
        end=N if side<0 else S
        openings=[c for c in DOORS[s,0][int(side>0)] if L<c<END]
        def near(a,offset=1.58):
            return shift(s*a)+side*offset
        # The passage runs at a slight angle. The vestibule beyond its
        # glass doors stays level in plan, with a separate sloping floor.
        bend=END-.012
        deck(s,0,[(L,near(L,1.397)),(bend,near(bend,1.410)),(bend,end),(L,end)])
        deck(s,0,[(bend,near(bend,1.410)),(R,near(R,1.410)),(R,end),(bend,end)])
        wall(s,0,1,side,end,L,R)
        wall(s,0,0,1,R,*sorted((end,near(R))))
        stripes(s,0,L,R,near,end)
        # The photograph-based corridor finishes at the spring line of
        # the vault. Continue above that line up to the office ceiling.
        g.loft(*[[(s*a,near(a,d),y) for a,d in
                   ((L,1.405),(bend,1.405),(bend,1.58),(L,1.58))]
                 for y in (2.537,3.36)],'paper')
        g.box(s*(bend+R-.006)/2,near(R,1.573),1.68,R-bend+.006,.032,3.36,'paper')
        # The south walls up to z=10.03 (including the jog off 117) are
        # shared with the adjacent offices in the inner wing.
        a,b=sorted((end,near(L) if side<0 else 10.03))
        g.box(s*(L-.046),(a+b)/2,1.68,.092,b-a,3.36,'paper')
        g.box(s*(L+.010),(a+b)/2,.059,.020,b-a,.118,'rule')
        walls,doors=[],[]
        bays.append([s,0,side,L,R,end,openings,None,walls,doors])
        h,v=partition_tools(g,s,group,walls,doors,hinges,F=0)
        if s>0 and side<0:
            # 105. The middle neck is visible between the pairs of
            # window rooms. Leave the turn at its north end unobstructed.
            v(31.03,N,-2.34,(-6.67,-1,-1),(-3.30,1,1))
            v(29.35,-7.52,-3.43,(-6.67,-1,-1),(-4.56,-1,1))
            h(-7.52,29.35+THICK,31.03-THICK)
            h(-5.99,L,29.35-THICK)
            h(-3.43,L,29.35-THICK)
            # Sheet 3 narrows the top of the side passage to about a metre.
            # Keep the two short wall returns, with no inferred swing.
            h(-8.54,31.03+THICK,31.28)
            h(-8.54,32.25,R)
            v(32.47,-8.54+THICK,-5.53-THICK,(-6.67,1,-1))
            h(-5.53,31.03+THICK,R)
            h(-2.34,31.03+THICK,R)
        elif s<0 and side<0:
            # 116. Two independent corridor doors. The smaller front
            # room connects back to the large shared space.
            h(-8.49,L,31.58,(27.40,-1,-1),(29.16,-1,1))
            v(28.34,N,-8.49-THICK)
            v(31.58,-8.49+THICK,near(31.58),(-4.49,1,-1),(-1.34,1,-1))
            h(-5.55,31.58+THICK,R)
            h(-2.34,31.58+THICK,R)
            h(-3.33,L,29.18,(27.96,-1,1))
            v(29.18,-3.33+THICK,near(29.18))
        elif s<0 and side>0:
            # 117. A window room beside the vestibule, and two larger
            # offices with south windows. The shared wall opens east.
            h(7.48,L,R,(26.20,1,-1),(32.04,1,1))
            v(28.72,7.48+THICK,S)
            v(31.08,near(31.08),7.48-THICK,(5.07,1,-1))
        # No division is visible in 104. Keep the entire room usable.
