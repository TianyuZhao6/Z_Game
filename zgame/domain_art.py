"""Desktop domain accents. All radii and timing come from the simulation."""
import math
import random
from functools import lru_cache

import pygame


def mist(surface, alpha):
    """Cache a continuous veil with several scales of cool, low-contrast haze."""
    rng = random.Random(83791)
    surface.fill((13, 10, 36, alpha))
    for w,h,strength in ((11,9,59),(29,22,31),(76,53,14),(154,105,6)):
        noise = pygame.Surface((w,h))
        for y in range(h):
            for x in range(w):
                n = rng.randrange(strength)
                noise.set_at((x,y),(n*2//3,n*4//9,n))
        surface.blit(pygame.transform.smoothscale(noise,surface.get_size()),(0,0),
                     special_flags=pygame.BLEND_RGB_ADD)


@lru_cache(maxsize=8)
def clearing(radius, inner_ratio):
    """Soft visibility falloff for the player and living lanterns."""
    side = radius*2+2
    stamp = pygame.Surface((side,side),pygame.SRCALPHA)
    stamp.fill((255,255,255,255))
    center = (radius+1,radius+1)
    for r in range(radius, int(radius*inner_ratio)-1,-1):
        t = max(0,(r/radius-inner_ratio)/(1-inner_ratio))
        pygame.draw.circle(stamp,(255,255,255,round(255*t*t*(3-2*t))),center,r)
    return stamp


@lru_cache(maxsize=60)
def _shell(radius, phase):
    center = radius+4
    layer = pygame.Surface((center*2,center*2),pygame.SRCALPHA)
    for j in range(6):
        angle = j*math.tau/6+phase*math.pi/90
        shape = [(center+math.cos(angle+a)*radius*d,center+math.sin(angle+a)*radius*d)
                 for a,d in ((-.43,.95),(-.2,1.0),(.2,1.0),(.43,.95),(.28,.83),(0,.73),(-.28,.83))]
        pygame.draw.polygon(layer,(255,186,64,58),shape)
        pygame.draw.polygon(layer,(255,217,121,180),shape,1)
        pygame.draw.aalines(layer,(255,247,193,242),False,shape[:4])
    return layer


def shield(screen, rect, t):
    r = max(22,round(max(rect.size)*.62))
    stamp = _shell(r,round(4*math.sin(t+rect.x*.002)))
    screen.blit(stamp,stamp.get_rect(center=rect.center))


def lantern(screen, x, y):
    from zgame.scene_art import _cast
    _cast(screen,x,y,164,79,(92,51,18))
    _cast(screen,x,y+6,60,21,(24,5,24,190))
    for d in (-1,1):
        pts = [(x+21*d,y+5),(x+10*d,y-2),(x+12*d,y-18),(x+4*d,y-30),
               (x+17*d,y-19),(x+15*d,y-3),(x+27*d,y+5)]
        pygame.draw.polygon(screen,(44,26,58),pts)
        pygame.draw.aalines(screen,(213,132,81),False,pts[:4])
    crystal = [(x,y-38),(x+9,y-18),(x,y-3),(x-9,y-18)]
    pygame.draw.polygon(screen,(255,157,53),crystal)
    pygame.draw.polygon(screen,(255,238,152),crystal,2)
    pygame.draw.line(screen,(255,250,221),(x,y-29),(x,y-9),3)
    _cast(screen,x,y-18,84,98,(127,51,12))


def cyclone(screen, x, y, storm, height):
    """Draw a twisting translucent funnel inside the simulation's range ring."""
    from zgame.scene_art import _cast
    radius = round(min(210, 44+storm.r*.7))
    h = round(height+radius*.46)
    width = 3*radius
    layer = pygame.Surface((width,h+radius+50),pygame.SRCALPHA)
    cx,cy = width//2,h+radius//2
    t = storm.t * .22 * storm.spin_dir
    def center(u):
        return cx+radius*u*.17*math.sin(t*1.65+u*3),cy-u*h

    _cast(screen,x,y,radius*3,radius,(14,93,135))
    _cast(screen,x,y-h*.56,radius*2,h*2,(24,60,110))
    for i in range(52):
        u = i/51
        r = round(radius*(.105+.87*u**1.8))
        px,py = center(u)
        pygame.draw.ellipse(layer,(40,118,211,round(66+54*u)),(px-r,py-.24*r,2*r,r*.49))
    # Sweep short, overlapping arcs around the visible half of the funnel.
    # They turn over at the rim instead of drawing a wire cage through the back.
    for j in range(12):
        u = ((j + t*2.7) % 12) / 12
        phase = math.sin(t*2+j*.77)
        start = -.23 + phase*.43
        path,low = [],[]
        for i in range(34):
            a = start + i/33*(math.pi+.34)
            v = max(.01, min(1,u+.15*(i/33-.5)))
            r = radius*(.14+.90*v**1.95)
            px,py = center(v)
            point = px+math.cos(a)*r*storm.spin_dir, py+math.sin(a)*r*.22
            path.append(point)
            low.append((point[0],point[1]+(7+14*v)*math.sin(math.pi*i/33)**.7))
        opacity = round(224*min(1,9*u,9*(1-u)))
        pygame.draw.polygon(layer,(65,173,240,round(.7*opacity)),path+low[::-1])
        pygame.draw.lines(layer,(148,235,255,opacity),False,path[2:31],3)
        pygame.draw.aalines(layer,(234,255,255,opacity),False,path[6:26])
    for j in range(3):
        px,py = center(1)
        r = radius*(1.13-j*.17)
        a = t*3.1+j*2.1
        pygame.draw.arc(layer,(182,248,255,238),(px-r,py-r*.24,2*r,r*.48),a,a+4.6,3)
        a = j*2.1-t*4
        pygame.draw.arc(layer,(178,244,255,220),(cx-radius,cy-radius*.3,2*radius,radius*.6),
                        a,a+1.54,3)
    screen.blit(layer,(round(x-cx),round(y-cy)))
