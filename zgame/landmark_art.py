"""Native landmark art. All geometry is projected from the encounter's world coordinates."""
from functools import lru_cache
from math import cos, sin, pi, tau
from random import Random

import pygame

from zgame import chapters, scene_art
from zgame.resonance import star


def _canvas(w, h):
    return pygame.Surface((w, h), pygame.SRCALPHA)


def _stamp(screen, sprite, x, y):
    screen.blit(sprite, sprite.get_rect(center=(round(x), round(y))))


def _bell():
    """Fluted, hollow coral lip facing right. The other outlet is its reflection."""
    s = _canvas(176, 232)
    # Fan out the ribbed neck. Lilac reflected light falls on the lower lip.
    for i in range(45):
        u = i/44
        points = [(0, 117 + 34*cos(pi*u)), (56, 109 + 56*cos(pi*u)),
                  (120, 104 + 97*cos(pi*u))]
        rgb = pygame.Color('#814349').lerp('#ffe8ce', .16 + .73*u + .1*sin(34*u))
        pygame.draw.lines(s, rgb, False, points, 10)
    def lip(angle, size=1):
        r = (1+.04*cos(9*angle)+.026*sin(14*angle))*size
        return (113+56*r*cos(angle)+12*r*sin(angle), 107+97*r*sin(angle))
    for inset, color in [(1.04,'#693645'),(1,'#ffe5d0'),(.94,'#bd765a'),(.89,'#f2a983')]:
        pygame.draw.polygon(s, color, [lip(a*tau/90, inset) for a in range(90)])
    for i in range(120):
        a = i*tau/120
        rgb = pygame.Color('#834639').lerp('#ffdebb', .5+.26*sin(a)+.18*cos(a*20))
        pygame.draw.line(s, rgb, (89,117), lip(a,.88), 7)
        if i % 6 == 0:
            pygame.draw.circle(s, '#ffefd8', lip(a,.975), 4)
    for i in range(34):
        u = i/34
        pygame.draw.ellipse(s, pygame.Color('#a75438').lerp('#2e1424', u),
                            (62+i*.78,64+i*1.4,61-1.7*i,110-i*3))
    rng = Random(83)
    for j in range(42):
        angle = j*tau/42
        x,y = lip(angle, rng.uniform(.88,.993))
        pygame.draw.circle(s,'#662136',(x,y),2)
        pygame.draw.circle(s,'#fffcea',(x-1,y-2),3)
    for j in range(18):
        x,y = rng.uniform(4,46),rng.uniform(78,144)
        r = rng.randint(3,9)
        pygame.draw.circle(s,'#ffdfb6',(x,y),r+3)
        pygame.draw.circle(s,'#843834',(x-1,y-2),r)
    return s


def _tree(width):
    """Grow three ivory hollows between the existing blossom canopy and roots."""
    s = _canvas(512, 468)
    bough = chapters.growth(chapters.SANCTUM, 0, 394, False)
    # Restrict the upper spray to the flowering tips of the painted branch.
    tips = bough.subsurface(107, 0, 280, 74).copy()
    for row in range(34):
        tips.fill((255,255,255,row*7),(0,73-row,280,1),pygame.BLEND_RGBA_MULT)
    s.blit(tips, (218, 0))
    s.blit(pygame.transform.flip(tips, True, False), (0, 26))
    rng = Random(976)
    def stem(root, tip, radius, bend):
        x,y = root
        arc = []
        for k in range(60):
            u = k/60
            p = (x+(tip[0]-x)*u+bend*sin(u*pi),
                 y+(tip[1]-y)*u+bend*sin(tau*u)*.27)
            arc.append((p, radius*(1-u**.8)))
        for scale,col in [(1,'#592a37'),(.93,'#995351'),(.82,'#daa484'),
                          (.71,'#ffe9d8'),(.57,'#d29679'),(.43,'#85494c')]:
            for p,r in arc:
                pygame.draw.circle(s,col,p,max(2,int(r*scale)))
        for j in range(15):
            (px,py),r = rng.choice(arc)
            p = px+rng.uniform(-.62,.62)*r,py
            pygame.draw.circle(s,'#fddab9',p,int(r*.14))
            pygame.draw.circle(s,'#6d3442',p,int(r*.1))
    for x in (42,108,178,350,432,479):
        stem((257,216),(x,52+(x%39)),38,46 if x>256 else -49)
    for x in (27,103,172,343,395,474):
        stem((256,265),(x,412-x%57),57,32 if x>256 else -32)
    stem((236,326),(263,47),78,25)
    for sign in (-1,1):
        stem((255+sign*53,315),(250-sign*12,96),34,sign*37)
        stem((249,310),(260+sign*126,421),27,sign*12)
        stem((249,310),(260+sign*68,441),20,-sign*9)
        stem((245,240),(260+sign*188,47),16,sign*12)
        stem((256,255),(258+sign*156,440),15,-sign*29)
        stem((244,242),(262+sign*101,33),15,sign*8)
        stem((246,357),(240+sign*24,436),17,sign*34)
        roots = chapters.growth(chapters.SANCTUM,2,206,sign>0)
        s.blit(roots,(0 if sign<0 else 306,320))
    s.blit(pygame.transform.flip(tips,True,False),(230,45))
    s.blit(tips,(4,76))
    s.blit(pygame.transform.flip(tips,True,False),(20,59))
    s.blit(tips,(211,79))
    return pygame.transform.smoothscale_by(s,width/512)


@lru_cache(maxsize=16)
def building(which, width, reverse, fire):
    """Landmarks reuse the stage masonry, lighting, painted roots and contact shadow."""
    if which == chapters.DEPTHS:
        return scene_art._growth(4, round(width*1.23), reverse, fire)
    if which == chapters.TIDES:
        coral = _canvas(512, 490)
        crown = chapters.growth(which, 2, 368, reverse)
        bell = _bell()
        coral.blit(bell, (325,209))
        coral.blit(pygame.transform.flip(bell,True,False), (11,209))
        coral.blit(crown, crown.get_rect(midbottom=(256,490)))
        return pygame.transform.smoothscale_by(coral, width/512)
    if which == chapters.SANCTUM:
        return _tree(width)
    return chapters.growth(which, 0, width, reverse)


@lru_cache(maxsize=16)
def _bubble(r):
    s = _canvas(4*r+4, 4*r+4)
    p = 2*r+2,2*r+2
    pygame.draw.circle(s, (78,203,247,60), p, 2*r)
    pygame.draw.circle(s, (186,244,255,210), p, 2*r, 2)
    pygame.draw.circle(s, (250,255,255,245), (r+2,r+2), max(1,r//2))
    return pygame.transform.smoothscale_by(s,.5)


@lru_cache(maxsize=16)
def _pickup(which, size):
    """Oversample facets and enamel once. Outlines stay visible on rose and dark stone."""
    s = _canvas(128,128)
    ink, pearl = '#2e192c', '#fffdf2'
    if which == chapters.TIDES:
        pygame.draw.circle(s, '#122a47', (64,64), 56)
        for i,col in enumerate(('#fff7e2','#5e83ac','#3d4e88','#478dc0','#72ddea','#c1fffc')):
            pygame.draw.circle(s,col,(64,64-i*4),51-i*5)
        pygame.draw.ellipse(s,'#effff9',(30,22,34,23))
        pygame.draw.circle(s,'#ffffff',(76,18),6)
        pygame.draw.arc(s,'#ffd8b8',(22,18,84,86),3.8,5.8,5)
    elif which == chapters.DEPTHS:
        vertices = [(75,3),(112,49),(90,93),(42,125),(18,70),(31,37)]
        colors = ['#f4defa','#ca78ff','#8233c3','#b684f6','#eabcff','#9940c2']
        for i,color in enumerate(colors):
            a,b = vertices[i],vertices[(i+1)%len(vertices)]
            pygame.draw.polygon(s,color,[(67,61),a,b])
            pygame.draw.line(s,'#fff4ff',a,(67,61),3)
        pygame.draw.polygon(s,ink,vertices,6)
        pygame.draw.polygon(s,pearl,[(75,16),(76,54),(52,90),(62,50)])
    elif which == chapters.MYCELIUM:
        for i,color in enumerate(('#562130','#ffe8a7','#c06218','#ff9d13','#ffd958')):
            r = 45-i*6
            pygame.draw.circle(s,color,(64,78),r)
            pygame.draw.polygon(s,color,[(64,1+i*9),(64-r+6,57),(64+r-6,57)])
        pygame.draw.arc(s,'#fff6df',(34,44,59,63),2.3,5.7,6)
        pygame.draw.circle(s,pearl,(49,56),8)
        pygame.draw.circle(s,pearl,(73,86),11)
        pygame.draw.circle(s,'#fff49c',(84,66),5)
    elif which == chapters.SANCTUM:
        for i,color in enumerate(('#6f193e','#ed5083','#ffb1c3','#fff0e4')):
            pts = []
            for j in range(80):
                a = j*tau/80
                d = sin(a)*(.5+.3*cos(a))*(1-i*.21)
                pts.append((61+54*cos(a)-49*d,67-43*cos(a)+15*sin(a)**2-56*d))
            pygame.draw.polygon(s,color,pts)
        pygame.draw.lines(s,'#8c244f',False,[(3,104),(25,105),(58,82),(89,52),(115,22)],4)
    else:
        # Scalloped shell, fanning out from a blue cabochon.
        for i in range(7):
            a = (i-3)*.43
            dx,dy = sin(a),-cos(a)
            x,y = 64+dx*(46+24*cos(a)),88+dy*(46+24*cos(a))
            for r,color in [(16,ink),(12,'#ffcb64'),(9,'#9b533f'),(6,'#ffefa1')]:
                pygame.draw.polygon(s,color,[(64+dy*r,105),(64-dy*r,105),
                                              (x-dy*r,y+dx*r),(x+dy*r,y-dx*r)])
                pygame.draw.circle(s,color,(x,y),r)
        for r,color in [(23,ink),(19,'#fde790'),(14,'#4199c6'),(9,pearl)]:
            pygame.draw.circle(s,color,(64,96),r)
    return pygame.transform.smoothscale(s,(size,size))


_LIGHT = ((92, 21, 48), (87, 25, 99), (111, 57, 10), (21, 68, 98), (81, 62, 29))


def _offer(screen, kind, point, t, near):
    x,y = point
    z = y-16-round(2*sin(3*t))
    scene_art._cast(screen,x,y,46,16,(15,11,36,179))
    scene_art._cast(screen,x,z,82 if near else 62,75,_LIGHT[kind])
    _stamp(screen,_pickup(kind,34 if kind==chapters.SANCTUM else 30),x,z)
    if sin(t*3.5)>.6:
        star(screen,(x-6,z-9),12*(sin(t*3.5)-.6),(255,255,239))


def _stream(screen, start, end, t):
    """Foam travels from the active mouth along the actual collision-clipped current."""
    x,y = start
    dx,dy = end[0]-x,end[1]-y
    for j in (-1,0,1):
        foam = []
        for k in range(29):
            f = k/28
            wave = sin(f*11-6*t+j*1.9)*5 + sin(f*25-9*t)*1.5
            foam.append((x+dx*f, y+dy*f+(wave+j*19)*(.32+.68*f)))
        pygame.draw.lines(screen,(57,156,211),False,foam,3)
        pygame.draw.aalines(screen,(151,222,255),False,foam)
        for i in range(3):
            n = int((t*22+i*9-j*3)%27)
            p = foam[n]
            pygame.draw.aalines(screen,(221,255,255),False,foam[n:n+4])
            scene_art._cast(screen,*p,42,23,(25,51,62))
            _stamp(screen,_bubble(2),p[0],p[1]-3)


def _vents(screen, node, project, x, y, width, t):
    for i,(start,end) in enumerate(node['paths']):
        ax,ay = project(*start)
        bx,_ = project(*end)
        side = 1 if bx > ax else -1
        sx,sy = x+side*width*.31,y-width*.32
        if node['phase'] == 'ready':
            for j in range(3):
                _stamp(screen,_bubble(7-j*2),sx+side*(15+j*13),sy-j*5+2*sin(t*3+j))
        elif node['phase'] == 'active' and i == node['slot']:
            scene_art._cast(screen,sx,sy,53,55,(45,93,133))
            for j in (-1,0,1):
                # A short falling jet joins the raised nozzle to the moving water.
                line = []
                for k in range(12):
                    u = k/11
                    line.append((sx+(ax-sx)*u+side*9*sin(pi*u),
                                 sy+(ay-sy)*u-8*sin(pi*u)+3*j))
                pygame.draw.aalines(screen,(201,247,255),False,line)


@lru_cache(maxsize=8)
def _glass(rx,ry):
    # Pale rim, transparent center. Keep sight of volleys on either side.
    s = _canvas(2*rx+8, rx+ry+8)
    x,y = rx+4,rx+4
    cap = pygame.Rect(0,0,s.get_width(),y)
    s.set_clip(cap)
    for i in range(rx):
        a = 15+int(107*(1-i/rx)**12)
        pygame.draw.circle(s,(86,209,244,a),(x,y),rx-i)
    pygame.draw.arc(s,(238,255,249,226),(4,4,rx*2,rx*2),0,pi,2)
    for r,angle in [(rx-4,.67),(rx-9,1.85),(rx-12,2.04)]:
        pygame.draw.arc(s,(253,255,248,156),(x-r,y-r,r*2,r*2),angle,angle+.32,2)
    s.set_clip(None)
    pygame.draw.ellipse(s,(109,223,252,25),(4,y-ry,rx*2,ry*2))
    pygame.draw.ellipse(s,(147,238,255,182),(4,y-ry,rx*2,ry*2),2)
    return s


def _shelter(screen, x, y, rx, ry, hits, t, front):
    if not front:
        scene_art._cast(screen,x,y,rx*3,ry*3,(5,44,63))
        return
    screen.blit(_glass(rx,ry),(x-rx-4,y-rx-4))
    for side in (1,-1)[:3-hits]:
        cx,cy = x+round(side*.89*rx),y-round(.44*rx)
        for offset in (-1,0,1):
            pygame.draw.aalines(screen,(183,232,250),False,[
                (cx,cy),(cx-7*side,cy+10*offset),
                (cx-13*side,cy+8*offset+3),(cx-23*side,cy+16*offset)])
    for i in range(3):
        p = x+(i-1)*18,y-rx+(i-1)**2*2
        pygame.draw.polygon(screen,(70,36,25),[(p[0]+6,p[1]),(p[0],p[1]+11),
                                              (p[0]-6,p[1]),(p[0],p[1]-11)])
        star(screen,p,8,(255,196,66) if i<hits else (99,108,120))
        if i<hits:
            star(screen,p,4,(255,255,218))
    for i in range(2):
        k = t*1.3+pi*i
        star(screen,(x+rx*cos(k),y+ry*sin(k)),3,(217,250,255))


def _lance(screen, a, b, phase, t, remaining, near):
    ax,ay = a
    dx,dy = b[0]-ax,b[1]-ay
    def point(k):
        return ax+dx*k,ay+dy*k
    if phase == 'ready':
        for j in range(9):
            k = (j+.36+.25*sin(3*t))/9
            p = point(k)
            scene_art._cast(screen,*p,36,20,(37,12,57))
            if near:
                pygame.draw.aaline(screen,(239,185,255),p,point(k+.043))
    elif phase == 'windup':
        pygame.draw.aaline(screen,(207,164,237),a,b)
        for j in range(3):
            k = min(1, remaining/.45)*(.32+j*.33)
            star(screen,point(k),4,(255,228,255))
    elif phase == 'active':
        for j in range(19):
            scene_art._cast(screen,*point(j/18),39,22,(39,5,61))
        pygame.draw.line(screen,(181,98,255),a,b,3)
        pygame.draw.aaline(screen,(255,249,255),a,b)
        star(screen,point(min(1,1-remaining/.32)),9,(255,230,255))


@lru_cache(maxsize=8)
def _spores(rx,ry):
    # Broad, uneven whorls stay low under enemies. No bright individual coin shapes.
    s = pygame.Surface((2*rx+36,2*ry+36))
    rng = Random(814)
    for i in range(21):
        a = tau*i/21
        r = rng.uniform(.68,.94)
        x = rx+18+cos(a)*rx*r
        y = ry+18+sin(a)*ry*r
        scene_art._cast(s,x,y,rx,ry,(20,11,2))
        scene_art._cast(s,x,y,61,21,(43,23,4))
        for j in range(22):
            q = a+j*.17
            p = round(x+cos(q)*j*1.5),round(y+sin(q)*j*.6)
            scene_art._cast(s,*p,9,6,(11,7,2))
    return s


def _sockets(screen,x,y,w,node,t):
    for i,(dx,dy) in enumerate(((.01,.57),(-.075,.39),(.09,.39))):
        cx,cy = x+dx*w,y-dy*w
        lit = i<node['slot'] and node['phase']!='rest'
        sprite = _socket(w,lit)
        _stamp(screen,sprite,cx,cy)
        if lit:
            scene_art._cast(screen,cx,cy,44,51,(72,32,16))
        if node['slot']==3 and node['phase']=='active':
            star(screen,(cx,cy),6+2*sin(t*12),(255,255,245))


@lru_cache(maxsize=8)
def _socket(w,lit):
    s = _canvas(64,108)
    for i,c in enumerate(('#773042','#ffddb2','#b66857',
                          '#ffcf82' if lit else '#582b43',
                          '#fff9ce' if lit else '#88536a')):
        rx,ry = 30-i*5,52-i*7
        pygame.draw.polygon(s,c,[(32+rx*sin(j*pi/18)**3,54-ry*cos(j*pi/18))
                                 for j in range(36)])
    pygame.draw.lines(s,'#9e4f42',False,[(31,86),(32,54),(42,37)],3)
    pygame.draw.line(s,'#9e4f42',(32,54),(23,37),3)
    return pygame.transform.smoothscale(s,(round(w*.13),round(w*.23)))


def _wave(screen,x,y,rx,ry,remaining):
    f = min(1,max(0,1-remaining/.48))**.55
    a,b = max(1,round(rx*f)),max(1,round(ry*f))
    pygame.draw.ellipse(screen,(203,73,126),(x-a,y-b,a*2,b*2),3)
    pygame.draw.ellipse(screen,(255,247,227),(x-a+1,y-b+1,a*2-1,b*2-1),1)
    for j in range(9):
        q = j*tau/9+.2
        p = x+a*cos(q),y+b*sin(q)
        scene_art._cast(screen,*p,52,32,(74,27,31))
        star(screen,p,6,(255,250,234))


def draw(screen, node, project, cw, t, front=False):
    """Draw ground effects below actors, material details and offerings in front."""
    kind,phase = node['kind'],node['phase']
    slot = node['slot']
    x,y = project(*node['anchor'])
    w = node['width']
    bottom = y+round(cw*.16)+w//10
    if not screen.get_rect().inflate(12*cw,12*cw).collidepoint(x,y):
        return
    if front and phase == 'ready':
        for i,p in enumerate(node['points']):
            if kind == chapters.TIDES or i == slot:
                _offer(screen,kind,project(*p),t+i*.38,node['near'])
        if kind == chapters.MYCELIUM and node['wait']:
            px,py = project(*node['points'][0])
            # Three small beads evaporate in sequence during the harvest window.
            for j in range(3):
                if node['time']>j:
                    star(screen,(px+(j-1)*9,py-35),3,(255,226,143))
    if kind == chapters.TIDES:
        if front:
            _vents(screen,node,project,x,bottom,w,t)
        elif phase == 'active':
            a,b = node['paths'][slot]
            _stream(screen,project(*a),project(*b),t)
        return
    if kind == chapters.DEPTHS:
        if phase != 'rest':
            a,b = node['paths'][0]
            if not front:
                _lance(screen,project(*a),project(*b),phase,t,node['time'],node['near'])
            elif phase != 'ready':
                p = x,y-round(w*.21)
                scene_art._cast(screen,*p,85,78,(111,23,117))
                star(screen,p,9,(255,241,244))
        return
    if kind == chapters.SANCTUM and front:
        _sockets(screen,x,bottom,w,node,t)
    if phase != 'active':
        return
    cx,cy = node['center']
    x,y = project(cx,cy)
    # Measure across many radii to suppress camera-dependent integer pixel rounding.
    # A world-axis vector projects to 1/sqrt(2) of each ellipse radius.
    dx,dy = project(cx+node['radius']*64,cy)
    rx = max(1,round(abs(dx-x)*2**.5/64))
    ry = max(1,round(abs(dy-y)*2**.5/64))
    if kind == chapters.ARCHIVE:
        _shelter(screen,x,y,rx,ry,node['hits'],t,front)
    elif kind == chapters.MYCELIUM and not front:
        spore = _spores(rx,ry)
        screen.blit(spore,spore.get_rect(center=(x,y)),special_flags=pygame.BLEND_RGB_ADD)
        for i in range(9):
            angle = i*tau/9+.18*t
            r = .7+.12*sin(i+2*t)
            scene_art._cast(screen,x+r*rx*cos(angle),y+r*ry*sin(angle),57,18,(38,19,3))
    elif kind == chapters.SANCTUM and not front:
        _wave(screen,x,y,rx,ry,node['time'])
