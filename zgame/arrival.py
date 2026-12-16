"""Short, skippable in-world boss arrivals. The simulation never ticks during a pan."""
from functools import lru_cache
import math
import sys

import pygame

from zgame import cast_art, chapters, desktop_hud, enemy_motion, locale_ui, scene_art


PALETTES = {
    'boss_mem': (255,202,119), 'boss_mist': (202,186,255),
    'boss_tide': (130,235,255),
    'boss_archive': (255,207,221)
}


def ease(t):
    t = min(1., max(0., t))
    return t*t*(3-2*t)


def play(game, screen, clock, state, player, enemies, bullets, shots, focus):
    bosses = game._find_all_bosses(enemies)
    if not bosses:
        return
    boss = min(bosses, key=lambda b: math.dist(b.rect.center, focus))
    home = game.calculate_iso_camera(*player.rect.center)
    pair = getattr(boss, "twin_id", None)
    cast = [b for b in bosses if b is boss or (pair is not None and getattr(b, "twin_id", None) == pair)]
    center = tuple(sum(b.rect.center[i] for b in cast)//len(cast) for i in (0,1))
    target = game.compute_cam_for_center_iso(*center)
    start = None
    try:
        game._play_effect_sfx('arrival-'+boss.type+'.wav')
        while True:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if ((event.type == pygame.KEYDOWN and event.key in
                     (pygame.K_SPACE, pygame.K_ESCAPE, pygame.K_RETURN))
                        or event.type == pygame.MOUSEBUTTONDOWN):
                    return
            # Prime the terrain cache before timing the shot on a cold start.
            t = 0. if start is None else (pygame.time.get_ticks()-start)*.001
            if t >= 1.2:
                break
            state.arrival = (cast, t)
            blend = ease(t/.28)*(1-ease((t-.88)/.32))
            cam = tuple(round(a+(b-a)*blend) for a,b in zip(home,target))
            game.render_game_iso(screen,state,player,enemies,bullets,shots,
                                 state.obstacles,override_cam=cam,copy_frame=False)
            if start is None:
                start = pygame.time.get_ticks()
            clock.tick(60)
    finally:
        state.arrival = None
        clock.tick()


@lru_cache(maxsize=3)
def _shade(w,h):
    # A soft camera matte, with a clear window around the subject.
    s=pygame.Surface((192,108),pygame.SRCALPHA)
    for y in range(108):
        for x in range(192):
            r=math.hypot((x-96)/95,(y-50)/58)
            s.set_at((x,y),(4,7,22,round(198*ease(r*.92))))
    return pygame.transform.smoothscale(s,(w,h))


def _blit(s, image, foot, opacity):
    art=image.copy()
    art.set_alpha(round(255*max(0,min(1,opacity))))
    s.blit(art,art.get_rect(midbottom=foot))


def _tide(screen, pos, size, t, u, fade):
    x,y=pos
    cast_art.effect(screen,5,pos,size*1.42,217*fade,flat=.38)
    if t<.53:
        fin=cast_art.sprite('bursts',1,1,round(size*.61))
        _blit(screen,fin,(x+round(size*(.36-.66*ease(t/.49))),y),1-ease((t-.27)/.26))
    if u>0:
        # Uncover the crown before the body. Clip the silhouette at the waterline.
        coil=cast_art.sprite('crown',0,1,round(1.34*size))
        height=max(1,round(u*coil.get_height()))
        visible=coil.subsurface((0,0,coil.get_width(),height))
        reflection=pygame.transform.flip(visible, False, True)
        reflection=pygame.transform.smoothscale_by(reflection,(1,.25))
        _blit(screen,reflection,(x,y+reflection.get_height()),.31*fade)
        _blit(screen,visible,(x,y-round(18*ease((u-.65)/.35))),1)
        spray=math.sin(math.pi*u)
        for sign in (-1,1):
            crest=cast_art.sprite('bursts',1,1,round(size*.49),sign<0)
            # Only the white wake at the waterline, leaving the dorsal fin behind.
            wake=crest.subsurface((0,int(crest.get_height()*.75),crest.get_width(),
                                  crest.get_height()-int(crest.get_height()*.75)))
            _blit(screen,wake,(x+sign*round(size*(.21+.45*u)),y+5),spray)


def _ritual(screen, boss, player, pos, size, t, u, fade, color, facing=0):
    x,y=pos
    kind=boss.type
    body,lift=enemy_motion.animate(boss,player,size,pygame.time.get_ticks())
    w,h=body.get_size()
    if kind=='boss_mem':
        # Gold glints bend into the open mouth, then snap shut.
        for i in range(9):
            a=math.tau*i/9
            r=size*(1-ease((t-.022*i)/.59))
            if r>2:
                p=(x+r*math.cos(a),y-h*.36+r*.42*math.sin(a))
                q=(p[0]+r*.23*math.cos(a+.25),p[1]+r*.12*math.sin(a+.25))
                pygame.draw.aaline(screen,color,p,q)
                pygame.draw.circle(screen,(255,244,201),p,2)
        body=enemy_motion.frame('boss_mem',size,facing,2 if u<.8 else 0)
        foot = (x,y+round(11*math.sin(math.pi*u)))
        _blit(screen,body,foot,u)
        if facing and u>.85:
            desktop_hud.twin_badge(screen, boss, body.get_rect(midbottom=foot))
    elif kind=='boss_mist':
        body=enemy_motion.frame('boss_mist',size,0,min(3,int(u*4)))
        for i in range(3):
            ang=t*3+i*math.tau/3
            loc=x+round(math.cos(ang)*w*.35),y-round((i*.13+u*.14)*h)
            scene_art._cast(screen,*loc,w*2,h,(100,77,188,round(135*fade)))
            scene_art._cast(screen,*loc,w,h//2,(175,194,255,round(113*fade)))
        _blit(screen,body,(x,y-round(lift+26*math.sin(math.pi*u))),ease((t-.22)/.53))
    else:
        body=cast_art.sprite("crown",2,0,round(1.48*size))
        # Close a wreath of pale petal silhouettes around the clock face.
        from zgame import landmark_art
        for i in range(10):
            a=math.tau*i/10+t
            r=(1.15-u*.68)*w
            petal=pygame.transform.rotate(landmark_art._pickup(chapters.SANCTUM,30),-math.degrees(a))
            _blit(screen,petal,(round(x+r*math.cos(a)),round(y-h*.4+r*.52*math.sin(a))),fade)
        _blit(screen,body,(x,y-round(lift+50*(1-u))),u)


def draw(game,screen,state,player,project):
    cast,t=state.arrival
    boss=cast[0]
    kind=boss.type
    color=PALETTES[kind]
    u=ease((t-.28)/.55)
    fade=1-ease((t-.83)/.28)
    matte=_shade(*screen.get_size())
    matte.set_alpha(round(255*fade*ease(t/.18)))
    screen.blit(matte,(0,0))
    pos=project(*boss.rect.midbottom)
    size=max(int(game.CELL_SIZE*.6)*2,boss.rect.w*2)
    if len(cast) == 2:
        for i, twin in enumerate(sorted(cast, key=lambda b: project(*b.rect.midbottom)[0])):
            foot = project(*twin.rect.midbottom)
            progress = ease((t-.19-.11*i)/.49)
            scene_art.contact(screen,*foot,size)
            _ritual(screen,twin,player,foot,size,t-.11*i,progress,fade,
                    desktop_hud.boss_accent(twin), facing=1 if i==0 else -1)
    else:
        scene_art.contact(screen,*pos,size)
        if kind=='boss_tide':
            _tide(screen,pos,size,t,u,fade)
        else:
            _ritual(screen,boss,player,pos,size,t,u,fade,color)
    if t<.12:
        return
    k=ease((t-.85)/.32)
    center=screen.get_width()//2
    area=desktop_hud.boss_area(screen,len(cast))
    name=locale_ui.tr("Twin Bosses of Memory" if len(cast)==2 else boss.boss_name)
    font_size=round(34-20*k)
    face=locale_ui.face_for(name,pygame.font.SysFont('Georgia',font_size),font_size,False,True)
    label=face.render(name,True,(255,246,231))
    cx=round(center+(area.left+10+label.get_width()/2-center)*k)
    cy=round(screen.get_height()*.79*(1-k)+(area.top+13)*k)
    rect=label.get_rect(center=(cx,cy))
    panel=rect.inflate(round(112*(1-k))+18,round(44*(1-k))+8)
    layer=pygame.Surface(panel.size,pygame.SRCALPHA)
    layer.fill((6,12,30,214))
    if k<.8:
        pygame.draw.line(layer,color,(8,panel.h-4),(panel.w-9,panel.h-4))
        stage=f"{state.current_level+1:02}   /   "+locale_ui.tr(chapters.NAMES[chapters.chapter(state.current_level)])
        tag=desktop_hud._label(stage,13,color)
        layer.blit(tag,tag.get_rect(midtop=(panel.w//2,3)))
    layer.blit(label,label.get_rect(center=(panel.w//2,panel.h//2+round(4*(1-k)))))
    layer.set_alpha(round(255*ease((t-.12)/.19)))
    screen.blit(layer,panel)
