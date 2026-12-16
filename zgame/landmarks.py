"""Optional desktop landmarks. Coordinates use the same world pixels as actor rects."""
import math
from collections import deque
from copy import deepcopy
import pygame
from zgame import chapters, locale_ui
from zgame.chapters import ARCHIVE, DEPTHS, MYCELIUM, TIDES, SANCTUM

DIRECTIONS = ((1, 0), (0, 1), (-1, 0), (0, -1))
REST = {ARCHIVE: 14., DEPTHS: 10., MYCELIUM: 15., TIDES: 12., SANCTUM: 6.}
HINTS = {
    TIDES: ("Take a pearl to send water out the opposite side", "拾取一侧潮珠，从另一侧喷出水流"),
    DEPTHS: ("Take the prism to fire along the violet line", "拾取棱晶，沿紫线释放晶光"),
    ARCHIVE: ("Take the seal for cover against 3 ordinary shots", "拾取印记，抵挡三枚普通敌弹"),
    MYCELIUM: ("Take dew for 2 HP or wait to slow enemies", "拾取露滴恢复 2 点生命，或等待孢子减速敌人"),
    SANCTUM: ("Collect 3 petals to clear nearby ordinary shots", "拾取三片花瓣，清除附近普通敌弹"),
}


def _step(tile, direction, count=1):
    return tile[0]+direction[0]*count, tile[1]+direction[1]*count


def _locations(game, state, player):
    """Pick an exposed structure near spawn without consuming gameplay RNG."""
    kind = chapters.chapter(state.current_level)
    cell, top, grid = game.CELL_SIZE, game.INFO_BAR_HEIGHT, game.GRID_SIZE
    start = player.rect.centerx//cell, (player.rect.centery-top)//cell
    occupied = {p for p, ob in state.obstacles.items() if not getattr(ob, 'nonblocking', False)}
    seen = {start: 0}
    queue = deque([start])
    while queue:
        p = queue.popleft()
        for d in DIRECTIONS:
            q = _step(p, d)
            if q not in seen and q not in occupied and min(q) >= 0 and max(q) < grid:
                seen[q] = seen[p]+1
                queue.append(q)
    items = {(i.x, i.y) for i in state.items}
    def pos(p):
        return (p[0]+.5)*cell, (p[1]+.5)*cell+top
    def open_tile(p):
        return p in seen and seen[p] > 1 and p not in items and p not in state.obstacles
    def lane(p, d, length):
        cells = []
        for i in range(1, length+1):
            q = _step(p, d, i)
            if q not in seen:
                break
            cells.append(q)
        return cells
    choices = []
    for last, pair in chapters.building_tiles(state, grid).items():
        if not pair:
            continue
        first, _ = pair
        a, b = pos(first), pos(last)
        anchor = ((a[0]+b[0])/2, (a[1]+b[1])/2)
        for base in dict.fromkeys((first, last)):
            for d in DIRECTIONS:
                p = _step(base, d)
                if not open_tile(p):
                    continue
                paths, points = [], [pos(p)]
                if (sum(d)<0 or kind==MYCELIUM) and kind!=TIDES and open_tile(_step(base,d,2)):
                    p = _step(base,d,2)
                    points = [pos(p)]
                score = abs(seen[p]-4) + (9 if sum(d)<0 and kind!=TIDES else 0)
                if kind == TIDES:
                    # Take either pearl to vent from the other mouth.
                    opposite = (-d[0], -d[1])
                    right = lane(base, d, 4)
                    left = lane(base, opposite, 4)
                    if len(left)<2 or len(right)<2 or not open_tile(left[0]):
                        continue
                    mouths = sorted([left, right], key=lambda r:r[0][0]-r[0][1])
                    pickups = [r[1] if open_tile(r[1]) else r[0] for r in mouths]
                    if len(set(pickups))!=2:
                        continue
                    points = list(map(pos,pickups))
                    paths = [(pos(r[0]), pos(r[-1])) for r in reversed(mouths)]
                    score += 1.25*(8-len(right)-len(left))
                elif kind == DEPTHS:
                    ray = lane(base, d, 5)
                    if len(ray)<3:
                        continue
                    paths = [(pos(base), pos(ray[-1]))]
                    score += (5-len(ray))*1.2
                elif kind == SANCTUM:
                    def exits(q):
                        return sum(_step(q, v) in seen for v in DIRECTIONS)
                    if exits(p)<2:
                        continue
                    route = [p]
                    for _ in range(2):
                        x, y = route[-1]
                        opts = [(x+u,y+v) for u in range(-3,4) for v in range(-3,4)
                                if 2 <= abs(u)+abs(v) <= 3 and open_tile((x+u,y+v))
                                and exits((x+u,y+v))>=2 and math.dist((x+u,y+v),base)<=4
                                and all(math.dist((x+u,y+v),q)>=1.9 for q in route)]
                        if not opts:
                            break
                        route.append(min(opts, key=lambda q: (sum(q)<sum(base), abs(math.dist(base,q)-2.5), -exits(q), q)))
                    if len(route)<3:
                        continue
                    points = list(map(pos,route))
                else:
                    space = sum(_step(p,v) in seen for v in DIRECTIONS)
                    score += 2*(3-space)
                choices.append((score, last, dict(
                    kind=kind, anchor=anchor, tile=last, first=first, points=points,
                    paths=paths, width=round(game.ISO_CELL_W*(1.77 if first!=last else 1.13)),
                    center=points[0], phase='ready', time=0., near=False, wait=False,
                    hits=3, slot=0, waves=0, healing=0, armed=True,
                    radius=cell*{ARCHIVE:1.65, DEPTHS:.38, MYCELIUM:2, TIDES:.68, SANCTUM:3}[kind])))
    return min(choices, key=lambda row:row[:2])[2] if choices else None


def start(game, state, player, saved=None):
    if game.IS_WEB:
        return
    node = _locations(game, state, player)
    if isinstance(saved, dict) and saved.get("kind")==chapters.chapter(state.current_level):
        try:
            tile = tuple(saved['tile'])
            first, _ = chapters.building_tiles(state, game.GRID_SIZE)[tile]
            if first == tuple(saved['first']) and saved['phase'] in ('ready','rest','windup','active'):
                node = deepcopy(saved)
                node['tile'] = tile
        except (KeyError, ValueError, TypeError):
            pass
    state.landmark = node
    state.landmark_clock = 0.
    state.landmark_notice = None
    state.falls = []


def _on_lane(point, path, width):
    (ax,ay),(bx,by) = path
    dx, dy = bx-ax, by-ay
    u = ((point[0]-ax)*dx + (point[1]-ay)*dy)/max(1,dx*dx+dy*dy)
    return 0 <= u <= 1 and math.hypot(point[0]-ax-u*dx,point[1]-ay-u*dy)<=width


def _ordinary(shot, game):
    return type(shot) is game.EnemyShot and not getattr(shot,'motif',None)


def _rest(n):
    n.update(phase='rest',time=REST[n['kind']],wait=False,armed=False)


def catch(game, state, shot):
    n = getattr(state,'landmark',None)
    if (n and n['kind']==ARCHIVE and n['phase']=='active' and _ordinary(shot,game)
            and math.dist((shot.x,shot.y),n['center']) <= n['radius']+shot.r):
        n['hits'] -= 1
        if n['hits']==0:
            _rest(n)
        return True
    return False


def _vent(game, state, n, dt, enemies):
    path = n['paths'][n['slot']]
    a,b = map(pygame.Vector2,path)
    drift = (b-a).normalize()*(game.CELL_SIZE*dt/3)
    for foe in enemies:
        if foe.hp<=0 or foe.is_boss or foe.type=='bandit':
            continue
        if _on_lane(foe.rect.center,path,n['radius']):
            game.collide_and_slide_circle(foe,state.obstacles.values(),drift.x,drift.y)
    for coin in state.spoils:
        if not _on_lane(coin.rect.center,path,n['radius']):
            continue
        delta = a-coin.rect.center
        if delta.length_squared()>0:
            delta.scale_to_length(min(delta.length(),game.CELL_SIZE*dt*2))
            coin.base_x += delta.x
            coin.base_y += delta.y
            coin._update_rect()
            state.spoil_spatial.update(coin)


def _say(state, en, zh):
    state.landmark_notice = (state.landmark_clock+1.7,en,zh)


def _activate(game, state, player, n, index, shots):
    k = n['kind']
    game._play_effect_sfx('landmark.wav')
    n.update(slot=index,center=n['points'][index],phase='active',time=3.,wait=False)
    if k==TIDES:
        _say(state,'Current released','潮流涌出')
    elif k==ARCHIVE:
        n['hits']=3
        _say(state,'Shelter  ·  3 shots','庇护  ·  可抵挡三枚普通敌弹')
    elif k==DEPTHS:
        n.update(phase='windup',time=.45)
        _say(state,'Crystal strike','晶光迸发')
    elif k==MYCELIUM:
        heal=min(2,player.max_hp-player.hp,6-n['healing'])
        if heal<=0:
            n.update(phase='ready',wait=True,time=0.)
            return
        player.hp+=heal
        n['healing']+=heal
        _say(state,f'Dew  +{heal} HP',f'露滴  +{heal} 生命')
        _rest(n)
    else:
        n['slot']+=1
        if n['slot']<3:
            n.update(phase='ready',time=0.)
            _say(state,f"Petals  {n['slot']} / 3",f"花瓣  {n['slot']} / 3")
        else:
            n.update(center=player.rect.center,time=.48,waves=n['waves']+1)
            shots[:]=[s for s in shots if not (_ordinary(s,game) and
                      math.dist((s.x,s.y),n['center'])<=n['radius'])]
            _say(state,'Petal wave','花瓣净化')


def _strike(game, state, player, n, enemies):
    n.update(phase='active',time=.32)
    for foe in enemies:
        if foe.hp<=0 or not _on_lane(foe.rect.center,n['paths'][0],n['radius']+foe.rect.w*.35):
            continue
        dmg=max(1,round(player.bullet_damage*(.5 if foe.is_boss else 1)))
        block=min(dmg,max(0,getattr(foe,'shield_hp',0)))
        foe.shield_hp-=block
        foe.hp-=dmg-block
        state.add_damage_text(*foe.rect.center,dmg,kind='hp_player')
        if foe.type=='mist_clone':
            foe._revealed=1.5


def update(game, state, player, enemies, shots, dt):
    state.landmark_clock+=dt
    if state.falls:
        state.falls[:] = [f for f in state.falls if state.landmark_clock-f.born < .28]
    n=state.landmark
    if n is None:
        return
    k=n['kind']
    distances=[math.dist(player.rect.center,p) for p in n['points']]
    close=min(distances) if k==TIDES else distances[min(n['slot'],len(distances)-1)]
    n['near']=close<=game.CELL_SIZE*4
    if k==DEPTHS:
        for foe in enemies:
            if getattr(foe, '_revealed', 0)>0:
                foe._revealed=max(0,foe._revealed-dt)
    if k==MYCELIUM:
        for foe in enemies:
            foe._in_spores=False
    if n['phase']=='ready':
        if not n['armed']:
            n['armed']=min(distances)>game.CELL_SIZE*.8
            return
        if k==MYCELIUM and n['near'] and not n['wait']:
            n.update(wait=True,time=3.)
        index=distances.index(close) if k==TIDES else n['slot']
        if close<=game.CELL_SIZE*.62 and (k!=MYCELIUM or
                (player.hp<player.max_hp and n['healing']<6)):
            _activate(game,state,player,n,index,shots)
        elif n['wait']:
            n['time']-=dt
            if n['time']<=1e-9:
                n.update(phase='active',time=3.,wait=False)
                _say(state,'Spore cloud  ·  Slow','孢子云  ·  减速')
    elif n['phase']=='rest':
        n['time']=max(0,n['time']-dt)
        if not n['time'] and n['waves']<2:
            n.update(phase='ready',slot=0,hits=3,center=n['points'][0],
                     armed=min(distances)>game.CELL_SIZE*.8)
    else:
        if n['phase']=='active':
            if k==TIDES:
                _vent(game,state,n,min(dt,n['time']),enemies)
            elif k==MYCELIUM:
                for foe in enemies:
                    foe._in_spores=(not foe.is_boss and foe.type!='bandit' and
                                    math.dist(foe.rect.center,n['center'])<=n['radius'])
        n['time']-=dt
        if n['time']<=1e-9:
            if n['phase']=='windup':
                _strike(game,state,player,n,enemies)
            else:
                _rest(n)


def hint(screen, state, n, player):
    """Keep the short local instruction clear of the boss bar and skill keys."""
    from zgame import desktop_hud
    note = state.landmark_notice
    if note and state.landmark_clock < note[0]:
        words = note[1:]
    elif n['near'] and n['phase']=='ready':
        words = HINTS[n['kind']]
        if not n['armed']:
            words = ("Step away to rearm", "离开后可再次拾取")
        elif n['kind']==MYCELIUM and (player.hp>=player.max_hp or n['healing']>=6):
            words = ("Dew will release slowing spores", "露滴即将释放减速孢子")
        elif n['kind']==SANCTUM and n['slot']==2:
            words = ("Last petal  ·  Clear ordinary shots", "最后一片花瓣  ·  清除普通敌弹")
    else:
        return
    label = desktop_hud._label(words[locale_ui.language()=='zh'], 14, (235,246,255))
    rect = label.get_rect(center=(screen.get_width()//2,screen.get_height()-32))
    if rect.right>screen.get_width()-208:
        rect.bottom=screen.get_height()-118
    panel=rect.inflate(34,14)
    pygame.draw.rect(screen,(12,21,40),panel,border_radius=12)
    pygame.draw.rect(screen,(88,139,158),panel,1,border_radius=12)
    screen.blit(label,rect)
