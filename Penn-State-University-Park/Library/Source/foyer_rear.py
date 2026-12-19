"""Gallery returns. Dimensions are metres in the existing foyer coordinates.

Penn State's Old Main evacuation sheets 5 (inverted) and 6 agree on two
openings either side of the mural. Sheet 6 places a small room to the west
and a gap in its far wall, with a passage and branches leading to 205.
Here the gallery width sets x. The north exterior wall limits depth to
17.7 m beyond the back of the gallery, so the plan's depth is scaled
independently. The colour change marks the limit of the photographic
study. Frame details, swing, heights and the partition widths are estimates.
"""


FLOOR, TOP = 4.32, 7.68
CX, PIVOT, PZ = 6.369, .853, -7.797
EDGE, REAR = 7.628, -7.871  # Embed slab ends 4.5 mm in the rear plaster.


def _opening(g):
    """Cut both openings in the full height plaster backing to the mural."""
    g.group('Rear | plaster')
    def wall(l, r, lo, hi):
        g.box((l+r)/2, -7.759, (lo+hi)/2, r-l, .233, hi-lo, 'plaster')
    # At ground level, the two narrow aisles under the gallery continue
    # straight through into the northern rooms. See foyer_north.fit.
    from foyer_north import CENTRE, HALF, TRANSOM
    wall(-7.785, 7.785, TRANSOM, FLOOR-.003)
    wall(-CENTRE+HALF, CENTRE-HALF, -.033, TRANSOM)
    for s in (-1, 1):
        wall(*sorted([s*(CENTRE+HALF),s*7.785]),-.033,TRANSOM)
    wall(-7.785, 7.785, 7.002, 9.533)
    wall(-CX+.941, CX-.941, FLOOR-.003, 7.002)
    for s in (-1, 1):
        wall(*sorted([s*(CX+.941), s*7.785]), FLOOR-.003, 7.002)


def _pair(g, s, hinges):
    x = CX*s
    side = 'East' if s>0 else 'West'
    g.group('Gallery | '+side+' rear casing')
    def B(u,z,y,w,b,h,m):
        g.box(x+u,z,FLOOR+y,w,b,h,m)
    # Saddle spans the join between the carpet and the white floor.
    B(0,-7.751,.006,1.884,.263,.020,'limestone')
    B(0,-7.666,.014,1.846,.024,.004,'brass')
    for k in (-1,1):
        B(k*.926,-7.757,1.339,.058,.274,2.686,'cream')
        B(k*.976,-7.597,1.35,.144,.13,2.7,'cream')
        B(k*.957,-7.523,1.35,.029,.018,2.699,'trim')
        B(k*1.04,-7.543,1.351,.023,.032,2.702,'limestone')
        B(k*.915,-7.693,1.31,.086,.032,2.62,'trim')
        B(k*.964,-7.899,1.34,.107,.053,2.68,'rule')
        B(k*.961,-7.929,1.34,.076,.015,2.68,'paper')
    B(0,-7.759,2.655,1.874,.274,.080,'cream')
    B(0,-7.588,2.746,2.13,.147,.195,'cream')
    B(0,-7.603,2.839,2.19,.20,.054,'limestone')
    B(0,-7.608,2.897,2.28,.223,.062,'trim')
    B(0,-7.91,2.688,2.04,.051,.085,'paper')
    for k in (-1,1):
        name = 'Gallery | '+side+' rear '+('left' if k<0 else 'right')
        g.group(name)
        hinges[name] = [x+k*PIVOT,PZ,-k,'rear',x]
        # Each leaf has one pane, three muntins and five intermediate rails.
        # The outside edge under rotation clears the 0.897 m jamb line.
        pane = [(x+k*u,PZ,FLOOR+y) for u,y in
                [(.072,.16),(.798,.16),(.798,2.485),(.072,2.485)]]
        g.face(pane,'crystal')
        for u in (.046,.813):
            B(k*u,PZ,1.316,.08,.071,2.584,'cream')
        for y,h in ((.099,.15),(2.54,.136)):
            B(k*.4295,PZ,y,.687,.071,h,'cream')
        for u in (.258,.4295,.601):
            B(k*u,PZ,1.323,.022,.038,2.31,'cream')
        for i in range(1,6):
            B(k*.4295,PZ,.17+i*.384,.687,.044,.025,'cream')
        for face in (-1,1):
            B(k*.43,PZ+.038*face,.094,.756,.006,.102,'b49156')
            B(k*.049,PZ+.04*face,1.201,.058,.009,.401,'936d3e')
            for y in (1.048,1.354):
                g.rod((x+k*.049,PZ+.04*face,FLOOR+y),
                      (x+k*.049,PZ+.101*face,FLOOR+y),.013,'brass',8)
            g.rod((x+k*.049,PZ+.101*face,FLOOR+1.033),
                  (x+k*.049,PZ+.101*face,FLOOR+1.369),.015,'brass',10)
        for y in (.25,1.31,2.35):
            g.rod((x+k*PIVOT,PZ-.022,FLOOR+y-.076),
                  (x+k*PIVOT,PZ-.022,FLOOR+y+.076),.012,'brass',8)


def fit(g,hinges,remove,origin):
    _opening(g)
    for s in (-1,1):
        _pair(g,s,hinges)
    # The lower and upper side openings are lined by foyer_205 and foyer_northglass.
