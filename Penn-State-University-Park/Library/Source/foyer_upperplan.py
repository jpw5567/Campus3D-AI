"""Upper-floor partitions from the University Park Old Main sheets 7–10.

The lawn is down on all four original sheets. On the two 2200 px east
rasters the pavilion centre is at x=800 and 858. Match the straight
corridor and three stair openings before interpolating the window rooms.
Recesses, widths, and inferred swings are schematic. Keep the room labels
and modeled openings in the same local metre coordinates.

X is a wall at fixed x, Z at fixed z. Each pair is a doorway centre and
the sign of its swing on the fixed axis. Leave broad openings clear. The
crossed square at the west stair is a shaft, not an accessible office.
"""

def fit(L,key):
    assert key in ('3','4')
    def X(x,a,b,*doors):
        L.wall(0,x,a,b,*doors)
    def Z(z,a,b,*doors):
        L.wall(1,z,a,b,*doors)
    top = key=='4'
    south = 9.0 if top else 10.03
    # Return stair east of 315/401. The narrow flight on sheet 9 heads
    # west into the tower bay near 401. Do not close its head or foot.
    Z(3.08,7.79,8.12)
    Z(3.08,11.00,11.33)
    X(11.33,3.08,south)
    X(7.79,4.45 if top else 3.08,south)
    if top:
        Z(4.45,1.46,7.79)
        _four_north(L,X,Z)
        _four_south(L,X,Z,south)
        _four_ends(L,X,Z)
        return [[-30,1.88,'417'],[-30.04,9.57,'419'],[-16.11,-2.42,'416'],
                [-11.18,-1.75,'415'],[-22.24,5.66,'420'],[-18.36,5.65,'421'],
                [-13.62,5.64,'422'],[-9.13,5.69,'423'],[1.95,6.77,'401'],
                [2.57,-7.06,'408'],[10.66,-1.71,'407'],[27.39,-.78,'405'],
                [31.11,8.38,'404']]
    _three_north(L,X,Z)
    _three_south(L,X,Z,south)
    _three_ends(L,X,Z)
    return [[-28.00,1.38,'312'],[-23.42,6.77,'313'],[-12.55,6.27,'314'],
            [-9.76,-1.78,'309'],[.55,7.23,'315'],[.05,-7.33,'308'],
            [28.56,.56,'304']]


def _three_north(L,X,Z):
    # 308. Three rooms across the back, three smaller bays each side.
    # The paired rectangles continue the four column locations over 205.
    for x in (-.85,2.11):
        X(x,-25.26,-21.66)
    Z(-21.66,-7.90,7.90,(-4.35,-1),(-2.77,-1),(-.16,-1),(2.91,-1))
    X(-3.61,-21.66,-11.85,(-18.99,-1),(-15.80,-1),(-12.57,-1))
    X(3.65,-21.66,-11.83,(-19.19,1),(-16.17,1),(-12.95,1))
    for z in (-18.28,-15.09,-11.85):
        Z(z,-7.90,-3.61)
    for z in (-18.56,-15.43,-11.83):
        Z(z,3.65,7.90)
    for x in (-1.36,1.36):
        for z in (-19.34,-11.62):
            L.post(x,z,1.12,1.36)
    L.post(-1.68,-5.18,.27,.31)

    # Two short offices face 308 to the east. On the west side the
    # partition lines stop at the centre-facing side of two open bays.
    X(1.55,-4.87,.32,(-2.99,1),(-1.18,1))
    Z(-4.87,1.55,7.90)
    Z(-2.18,1.55,7.90)
    X(7.90,-4.87,.32)
    X(-7.90,-4.87,.32)
    for x in (-4.61,-1.48):
        X(x,-2.46,.32)
    for x in (-4.43,-1.67):
        L.post(x,-2.25,.31,.41)

    # 309, west service bay and elevator. The faces of the solid shaft
    # line up with the stair core one level below.
    X(-17.37,-4.87,.32)
    Z(-1.71,-21.93,-17.37,(-18.19,-1))
    L.post(-20.51,-.69,2.52,1.89)
    X(-12.17,-4.87,.32,(-2.41,-1))
    Z(-2.87,-11.02,-7.90)
    Z(.32,-21.93,21.93,(-18.41,-1),(-16.47,-1),(-11.14,-1),
      (0,0,2.04),(9.79,-1),(12.94,-1),(16.54,-1),(18.11,-1),(20.72,-1))
    # East rooms and the offset recess at the hall end of the restroom.
    for x in (10.58,14.01,17.46):
        X(x,-4.87,.32)
    X(20.05,-1.18,.32)
    Z(-1.18,20.05,21.93)


def _three_south(L,X,Z,south):
    # 313 and 314. The west wall of 313 stays closed against the 312 suite.
    Z(3.08,-25.43,7.79,(-23.95,1),(-11.42,1),(.05,1))
    X(-18.00,3.08,south)
    Z(5.74,-22.03,-19.15)
    X(-22.03,5.74,south)
    X(-13.69,3.08,south,(6.72,-1))
    X(-10.55,3.08,south)
    # 315 has three columns and offset rooms at each end under the tower.
    X(-4.35,3.08,5.71)
    Z(5.71,-10.55,-4.35,(-5.01,1))
    X(-7.01,5.71,7.18,(6.41,-1))
    Z(7.18,-7.01,-4.08,(-4.86,1))
    X(-4.08,7.18,south)
    X(4.72,6.39,south,(7.48,1))
    Z(6.39,4.72,7.79)
    for x in (-1.67,1.69,4.40):
        L.post(x,5.17,.41,.45)

    # South rooms between the return stair and 304.
    Z(3.08,11.33,25.43,(13.16,1),(19.53,1),(23.18,1))
    X(14.94,3.08,south,(5.78,1))
    X(18.08,3.08,south)
    X(21.64,3.08,south,(6.36,-1))
    Z(6.85,11.33,14.94,(14.17,1))
    Z(6.85,14.94,18.08,(15.72,1))


def _three_ends(L,X,Z):
    # 304. The centre of this suite wraps the window rooms on both ends.
    X(25.43,-4.87,10.03,(1.70,0,1.66),(5.05,1))
    X(29.36,-10.52,-2.43,(-9.81,-1),(-7.41,-1),(-4.32,-1))
    X(31.08,-12.18,.13,(-8.47,1),(-4.07,1))
    Z(-10.52,29.36,31.08)
    for z in (-9.03,-6.75,-2.43):
        Z(z,25.43,29.36)
    for z in (-5.67,-2.43):
        Z(z,31.08,34.94)
    # Sheet 7. The last window room opens south onto 304, just east
    # of the corner, leaving the west face of that room uninterrupted.
    Z(.13,31.08,34.94,(31.86,-1))
    Z(3.08,25.43,29.63)
    X(29.63,3.08,3.74)
    X(29.01,6.59,13.88)
    Z(6.59,29.01,34.94,(32.24,1))
    Z(7.76,25.43,29.01,(28.27,1))

    # Sheet 8. The offset on the party wall is a solid pier. The small
    # room immediately west of 313 opens only westward from suite 312.
    X(-25.43,-4.87,10.03,(1.70,0,2.0))
    L.post(-25.43,7.22,.58,.71)
    Z(3.08,-28.19,-25.43)
    Z(-8.89,-34.94,-25.43,(-30.04,-1),(-28.52,-1))
    X(-29.30,-12.18,-8.89)
    X(-31.38,-8.89,3.37,(-8.13,-1),(-4.73,-1),(-1.32,-1))
    Z(-5.63,-34.94,-31.38)
    Z(-2.22,-34.94,-31.38)
    Z(.73,-34.94,-31.38)
    Z(-7.35,-29.67,-25.43,(-27.40,1))
    X(-29.67,-7.35,.32,(-4.01,1),(-.71,1))
    Z(-5.54,-29.67,-25.43)
    Z(-3.10,-29.67,-25.43)
    Z(.32,-29.67,-25.43)

    Z(3.37,-34.94,-31.38,(-32.10,1))
    X(-31.91,4.58,6.25)
    Z(6.25,-34.94,-30.46)
    X(-31.22,6.25,13.88,(7.86,-1))
    X(-28.19,3.08,13.88,(7.20,1),(9.09,1))
    Z(8.26,-28.19,-25.43)
    Z(9.89,-31.22,-28.19,(-28.92,1))


def _four_north(L,X,Z):
    # 408. The open work area in the rear pavilion narrows to a
    # passage between offices before widening again at the hall.
    X(-1.34,-23.75,-20.12,(-21.11,-1))
    X(1.34,-23.75,-20.12,(-20.94,1))
    Z(-20.12,-1.34,1.34,(.05,0,1.53))
    X(-1.05,-20.12,-11.74,(-18.06,-1),(-14.93,-1))
    X(1.04,-20.12,-9.11,(-16.79,1),(-13.48,1),(-10.33,1))
    Z(-18.94,-7.0,-1.05,(-4.43,-1))
    for z in (-15.62,-11.74):
        Z(z,-7.0,-1.05)
    for z in (-18.94,-15.62,-11.74,-9.11):
        Z(z,1.04,7.0)
    X(-1.82,-11.74,.32,(-10.21,-1),(-6.57,-1),(-4.23,-1),(-1.16,-1))
    for z in (-9.11,-5.85,-2.57):
        Z(z,-7.0,-1.82)
    # North-west closet and the continuation on either side of 408.
    # The closet is wider than its symbol, moving the hinged opening
    # away from the low roof hip so the open leaf clears the slope.
    Z(-20.51,-7.0,-3.09)
    X(-3.68,-20.51,-18.94)
    X(-5.04,-2.57,.32)
    Z(-.28,-1.82,1.78,(-.03,0,1.88))
    X(1.78,-2.57,.32,(-1.15,1))
    X(4.92,-2.57,.32)
    Z(-2.57,1.78,7.0,(6.31,1))
    L.post(2.12,-5.89,.59,.45)

    # 416, 415 and 407. The west stair and shaft shown on both sheets are
    # adjacent to the narrow recess leading to the restroom.
    X(-17.50,-3.95,.32)
    # Sheet 10. A separate shallow bay opens into the hall between
    # the restroom and 416. The plan does not identify its use.
    Z(-.79,-17.50,-16.14)
    X(-16.14,-.79,.32)
    X(-13.40,-3.95,.32,(-.61,-1))
    X(-7.0,-3.95,.32)
    Z(-1.89,-21.93,-17.50,(-18.25,-1))
    L.post(-20.49,-.78,2.53,2.05)
    Z(.32,-21.93,21.93,(-18.20,-1),(-16.84,-1),(-15.54,-1),(-10.57,-1),
      (-6.26,-1),(-.01,0,2.76),(5.66,-1),(10.98,-1),(15.89,-1),(18.31,-1),(20.76,-1))
    X(7.0,-3.95,.32,(-.99,1))
    for x in (13.91,17.53):
        X(x,-3.95,.32)
    X(20.14,-1.18,.32)
    Z(-1.18,20.14,21.93)


def _four_south(L,X,Z,south):
    # Four offices across the western wing each have their own hall door.
    Z(3.08,-23.76,7.79,(-21.84,1),(-18.49,1),(-13.08,1),(-9.03,1),
      (.12,1),)
    for x in (-20.00,-15.97,-11.42,-7.86):
        X(x,3.08,south)
    # The partition south of the tower approach turns twice. The southeast
    # office opens into 401 beneath the short connecting stair on the plan.
    # Sheets 9 and 10 agree. The middle room has a closed west wall
    # shared with 423. Both small rooms open east into 401. The third
    # door faces north into 401, with a short return between the two.
    X(-4.39,3.08,5.094,(4.17,-1))
    Z(4.86,-7.86,-4.39)
    X(-4.78,4.86,5.094)
    Z(5.094,-4.78,-1.99)
    L.post(-1.99,4.972,.394,.344)
    X(-3.46,5.094,6.799,(6.117,-1))
    Z(6.799,-7.86,-1.76,(-2.58,1))
    X(-1.76,6.799,south)
    X(4.26,4.45,south,(7.17,1))
    L.post(1.61,5.23,.38,.40)
    # Sheet 9. Three offices have one entrance each, followed by a
    # fourth opening into the short passage that turns east toward 404.
    Z(3.08,11.33,26,(13.54,1),(16.41,1),(19.91,1),(24.93,1))
    for x in (15.82,19.04,23.15):
        X(x,3.08,south)
    Z(4.29,23.15,23.88)
    L.post(25.49,8.15,1.02,1.70)


def _four_ends(L,X,Z):
    # Sheet 10 shows a continuous wall between 417 and 419.
    # Only the short corridor leading south provides entry to 419.
    X(-26,-3.95,3.08,(1.70,0,2.19))
    Z(-6.20,-34.05,-26,(-27.61,-1))
    Z(-3.21,-29.31,-26)
    X(-29.31,-3.21,.32,(-.42,1))
    Z(.32,-29.31,-26)
    X(-23.76,3.08,9.0)
    Z(3.08,-26,-23.76,(-25.15,1))
    X(-27.78,3.08,5.57)
    Z(5.57,-34.05,-27.78)

    # 405. The north end is a sequence of adjoining window rooms with
    # a short cross-passage leading into the open bay on the hall.
    X(26,-3.95,9.0,(1.70,0,1.92),(5.72,1))
    X(29.43,-11,4.72,(-8.65,1),(-5.58,1),(-3.09,1),(2.29,1))
    Z(-6.76,26,29.43,(28.78,-1))
    Z(-7.82,29.43,34.05)
    Z(-4.69,29.43,34.05)
    Z(-4.91,26,26.99)
    Z(1.57,29.43,34.05)
    Z(4.72,26,34.05)
    L.post(26.76,4.35,1.39,.71)
