"""Berkey west café doors. Dimensions estimated. Open in Blender.
The two leaf ranges rotate about their own hinge in the WebGL preview.
"""
from math import pi
from creamery_shell import Frame

def build(r):
    from side import AL, EDGE, GLASS, SHADOW, stripe
    x=25.292
    mid=9.43
    f=Frame(r,x,10.447,pi/2)
    for z in (8.453,10.407):
        r.box(x,z,1.612,.136,.080,3.224,AL,True)
        r.box(x+.068,z,1.166,.019,.049,2.30,EDGE)
    r.box(x,mid,2.357,.155,2.034,.096,AL)
    r.box(x,mid,2.780,.043,1.91,.75,GLASS)
    r.box(x,mid,3.180,.142,2.03,.091,AL)
    r.box(x,mid,.008,.231,2.032,.016,SHADOW)
    r.box(x,mid,.017,.067,1.905,.003,EDGE)
    stripe(f,.075,1.959,2.604)
    r.d['westDoors']=[]
    for s in (1,-1):
        hx,hz=x+.031,mid-s*.913
        yaw=s*pi*83/180
        a=Frame(r,hx,hz,yaw)
        # Bounds refer only to the moving mesh, not the jambs or hinge pins.
        first=(len(r.d['boxes']),len(r.d['rods']))
        a.box(0,s*.454,1.196,.015,.778,1.958,GLASS)
        for t in (0,.872):
            a.box(0,s*t,1.162,.052,.07,2.274,AL)
            a.box(.027,s*t,1.166,.005,.047,2.264,EDGE)
        for y,h in ((.124,.196),(1.005,.061),(2.237,.123)):
            a.box(0,s*.433,y,.052,.805,h,AL)
        # Long pull outside and a push rail inside.
        a.tube(.109,s*.803,1.143,.016,1.744,EDGE,10)
        for h in (.32,1.962):
            r.rod(*a.pt(.02,s*.803),h,*a.pt(.109,s*.803),h,.014,AL,8)
        a.box(-.064,s*.439,1.022,.062,.793,.065,SHADOW)
        a.box(-.096,s*.439,1.032,.013,.735,.043,EDGE)
        a.box(-.039,s*.182,2.216,.051,.331,.064,SHADOW)
        r.d['westDoors'].append([hx,hz,yaw,first[0],len(r.d['boxes']),first[1],len(r.d['rods'])])
        for y in (.225,1.14,2.08):
            r.rod(hx,hz,y-.07,hx,hz,y+.07,.024,AL,9)
            r.box(hx,hz-.022*s,y,.029,.062,.105,SHADOW)
