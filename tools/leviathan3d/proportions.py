"""Render the live combat skins in the coordinate system of the B3/B1 sheet."""
from pathlib import Path
import math
import sys
from types import SimpleNamespace

import numpy as np
import pygame as pg

sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
from zgame import dragon_mesh,dragon_rig,vesper


def project(renderer,form,view):
    dark=form.dark
    boss=SimpleNamespace(windup=0.,abyssal=dark,submerged=False,surfacing=0.)
    vesper.init(boss)
    boss.heading=boss.aim=math.pi*.75
    dragon_rig.solve(boss,(0,0),156,0.,1.,None)
    rig=boss._flight_rig
    rig.yaw=-math.pi
    rig.clock=rig.glide_lift=rig.bank=0.
    unit=(3.36+.56*dark)/dragon_rig.N
    line=[(pg.Vector2(j*unit,0),pg.Vector2(j*unit,0),0.,0.) for j in range(dragon_rig.N+1)]
    nodes=dragon_rig.extend_trunk(rig,line)
    nose=.406 if dark else .343
    length=nodes[-1][0].x+nose
    scale=1102/length
    if dark:
        boss.windup=.001
    pose=form.pose(boss,rig,nodes,1.,orthographic_study=True)
    # Model X goes from the skull to the end of the tail. Recover
    # the camera-free coordinates before applying each view.
    proj=np.eye(3)
    if view=='top':
        proj=np.array([[1,0,0],[0,0,1],[0,-1,0]])
    if view=='front':
        proj=np.array([[0,0,1],[0,1,0],[-1,0,0]])
        scale=498 if dark else 510
    pose[:,:3]=scale*(proj@pose[:,:3])
    w,h=(400,406) if view=='front' else (1152,240)
    pose[:,0,3]+=w/2 if view=='front' else 14+scale*nose
    pose[:,1,3]+=h/2
    if view=='front':
        pose[:,1,3]+=-21 if dark else 66
        # Clip behind the skull. Otherwise the fluke and forelegs project
        # through the background of the face study on the same sight line.
        pose[:,2,3]-=8192-scale*(.46 if dark else .82)
        if not dark:
            for j,name in enumerate(form.names):
                if name.startswith(('fore.', 'hind.')):
                    pose[j,2,3]=-10000.
    renderer.resize((w,h))
    renderer.render.use()
    renderer.render.clear(0,0,0,0,depth=1)
    renderer.ctx.enable_only(renderer.ctx.DEPTH_TEST)
    shader=renderer.shader
    shader['viewport'].value=(0,0,w,h)
    shader['dark'].value=float(dark)
    shader['wave'].value=1.23 if dark else -.23
    shader['deploy'].value=1.
    renderer.bones[:len(pose)]=pose.transpose(0,2,1)
    shader['bones'].write(renderer.bones.tobytes())
    form.texture.use(0)
    for j,part in enumerate(form.parts):
        shader['glow'].value=float(j==1)
        part.render()
    renderer.ctx.copy_framebuffer(renderer.resolve,renderer.render)
    surface=pg.image.frombytes(renderer.resolve.read(components=4,alignment=1),(w,h),'RGBA')
    print('ABYSS' if dark else 'TIDE',view,surface.get_bounding_rect(100))
    return surface


def sheet(reference=None,*,pair=False):
    pg.display.init()
    pg.font.init()
    pg.display.set_mode((1,1),pg.HIDDEN)
    renderer=dragon_mesh.prepare()
    canvas=pg.Surface((1536,1024))
    canvas.fill('#0a152b')
    if reference and not pair:
        source=pg.image.load(str(reference))
        if source.get_size()!=canvas.get_size():
            raise ValueError('Expected the 1536 x 1024 B3/B1 reference')
        canvas.blit(source,(0,0))
    def label(text,xy,sz=22,color='#93adcc'):
        if not reference or pair:
            canvas.blit(pg.font.Font(None,sz).render(text,True,color),xy)
    def draw_view(form,view,xy):
        surface=project(renderer,form,view)
        if reference and not pair:
            surface.set_alpha(140)
        canvas.blit(surface,xy)
    label('LEVIATHAN    /    G27      +      COMBAT PROPORTIONS',(26,17),27,'#f1ebe1')
    label('NEUROSURVIVOR    /    STAGE 20                                      ORTHOGRAPHIC STUDY',(941,18))
    for y in (51,489,983):
        pg.draw.line(canvas,'#355470',(26,y),(1511,y))
    for i,form in enumerate(renderer.forms):
        y=444*i
        label(('01    TIDE','02    ABYSS')[i],(26,69+y),28,'#8aebf2')
        draw_view(form,'front',(22,58+478*i))
        for view,cy in [('side',179+i*459),('top',355+i*489)]:
            pg.draw.line(canvas,'#172a43',(410,cy),(1512,cy))
            draw_view(form,view,(396,cy-120))
            label(view.upper(),(410,cy+69))
    for x,txt in [(410,'0'),(675,'24'),(1016,'55'),(1237,'75'),(1512,'100%')]:
        pg.draw.line(canvas,'#627f9e',(x,458),(x,471))
        label(txt,(x-8,472),17)
    label('B3   /   B1          SHARED SCALE FROM NOSE TO TIP     +     FRONT VIEWS ENLARGED',(26,996),18)
    if pair:
        source=pg.image.load(str(reference))
        if source.get_size()!=canvas.get_size():
            raise ValueError('Expected the original 1536 x 1024 B3/B1 sheet')
        board=pg.Surface((3072,1024))
        board.blit(source,(0,0))
        board.blit(canvas,(1536,0))
        return board
    return canvas


if __name__=='__main__':
    destination=Path(sys.argv[1])
    if destination.exists():
        raise SystemExit('Choose an unused output path')
    pg.image.save(sheet(sys.argv[2] if len(sys.argv)>2 else None,pair='--pair' in sys.argv),str(destination))
