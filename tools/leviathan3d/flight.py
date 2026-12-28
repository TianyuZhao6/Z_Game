"""Leviathan flight study. Metres in the study rig, Y up, muzzle along +X."""
import math
import numpy as np
from scipy.interpolate import CubicSpline, PchipInterpolator
from scipy.ndimage import gaussian_filter1d

COUNT = 56
LENGTH = 18.6
DURATION = 26
FPS = 60
station = np.linspace(0.,1.,COUNT+1)
diameter = PchipInterpolator(np.arange(11)/10,
                            [.75,.8,.95,1.,.98,.93,.88,.8,.65,.4,.12])
# We author speed, heading, and lift separately. This lets the animal bank
# through a long arc without a change of speed shortening the spine.
def curve(keys):
    return PchipInterpolator(*zip(*keys),extrapolate=False)


def ease(x):
    x = np.clip(x,0.,1.)
    return x*x*(3-2*x)


def pulse(t,a,b,c,d):
    return ease((t-a)/(b-a))*(1-ease((t-c)/(d-c)))


def unit(a):
    return a/np.maximum(1.e-10,np.linalg.norm(a,axis=-1,keepdims=True))


def rotation(x=0,y=0,z=0):
    a,b = math.cos(x),math.sin(x)
    c,d = math.cos(y),math.sin(y)
    e,f = math.cos(z),math.sin(z)
    return np.array([[c*e,d*b*e-a*f,d*a*e+b*f],
                     [c*f,d*b*f+a*e,d*a*f-b*e],[-d,c*b,c*a]])


def transform(origin,r):
    m = np.eye(4)
    m[:3,:3] = r
    m[:3,3] = origin
    return m


distance = curve([(-5,-15),(0,0),(3,10.2),(4.7,13.6),(7.8,22.6),
                  (10,31),(12.6,39.7),(14.2,47),(16,54),(18.7,63),
                  (20.4,67),(21.05,68.2),(22.5,78),(24.5,86.5),(26,91),(30,105)])
bearing = curve([(-32,-10),(-20,9),(-12,-13),(-1,6),(7,-6),(11,1),(14,20),
                 (19,90),(24,158),(28,178),(36,189),(42,174),(46,142),
                 (51,78),(56,18),(61,-6),(69,4),(75,18),(80,2),
                 (84,-30),(90,-105),(96,-171),(110,-178)])
pitch = curve([(-32,-3),(-23,26),(-16,-31),(-9,34),(-2,-28),(4,30),
               (10,-22),(14,7),(18,52),(22,5),(27,-32),(33,26),(39,-8),
               (44,-39),(49,-22),(53,8),(57,41),(63,-21),(67,16),
               (70,27),(76,-27),(80,0),(86,41),(90,14),(97,-19),(108,3)])
bank = curve([(-3,-12),(0,10),(2.9,-22),(4.3,11),(5.8,37),(6.9,85),
              (8.5,45),(10,3),(11.6,-26),(13.9,-62),(15.3,-106),
              (16.8,-52),(18.2,-14),(19.7,22),(20.8,31),(22.4,-24),
              (24,-34),(25.7,-60),(27,-32)])
# Yaw and pitch are sampled by distance, followed by a low-pass spline.
s = np.linspace(-26,100,1261)
guide = CubicSpline(s,gaussian_filter1d(np.deg2rad(np.c_[bearing(s),pitch(s)]),8,axis=0))
lag = np.interp(station,[0, .0536, .125, .22, .6, 1],[0,.08,.18,.30,.62,.98])


def spring_tracks():
    """Integrate damped follow-through at 120 Hz, including preroll.

    Store the resulting angles so arbitrary scrubbing and offline playback
    give exactly the same pose. A moving parent drives the next joint.
    """
    times = np.arange(-2.,DURATION+.21,1/120)
    travel = distance(times)
    steering = guide(travel)
    fluke = guide(travel-LENGTH)
    currents = np.c_[steering,fluke,np.deg2rad(bank(times))]
    rates = np.gradient(currents,1/120,axis=0)
    accel = np.gradient(rates,1/120,axis=0)
    force = np.clip(-.20*rates-.044*accel,-.45,.45)
    state = np.zeros((7,5))
    velocity = state.copy()
    result = []
    omega = np.linspace(14.,9.8,7)[:,None]
    for drive in force:
        target = np.vstack((drive,state[:-1]*.86))
        velocity += (omega**2*(target-state)-1.49*omega*velocity)/120
        state += velocity/120
        result.append(state.copy())
    return CubicSpline(times,np.array(result))


springs = spring_tracks()


def motion(t,armor):
    """Tangent-space spline IK with length projection and transported roll."""
    u = station
    travel = float(distance(t))
    yaw,lift = guide(travel-LENGTH*u).T
    # Long, independent travelling stroke. The front gathers before the jaw
    # opens. The strike impulse moves towards the fluke after the head passes.
    phase = 2.12*t-6.15*u
    local = t-lag
    load = pulse(local,19.1,20.42,20.86,21.65)
    strike = pulse(local,20.84,21.66,22.35,23.3)
    yaw = yaw+(.04+.115*u)*np.sin(phase)+.18*load*np.cos(u*4.8)
    lift = lift+.104*np.sin(phase+.83)+(.29*load-.18*strike)*np.cos(u*5.3)
    # Spread a bend instead of kinking one joint, including at the tail.
    yaw,lift = gaussian_filter1d(np.stack([yaw,lift]),1.48,axis=1,mode='nearest')
    forward = np.stack([np.cos(yaw)*np.cos(lift),np.sin(lift),
                        np.sin(yaw)*np.cos(lift)],axis=1)
    lengths = unit(forward[1:]+forward[:-1])*(LENGTH/COUNT)
    p = np.vstack((np.zeros(3),-np.cumsum(lengths,axis=0)))
    # Fold the projected world displacement into the tracking camera. Keep
    # enough parallax to see the chest rise and the accelerating dive.
    side = np.stack([-np.sin(yaw),np.zeros_like(yaw),np.cos(yaw)],axis=1)
    up = np.cross(side,forward)
    roll = np.deg2rad(bank(local))*(1-.24*u)+.084*np.sin(phase-1.8)
    c,k = np.cos(roll)[:,None],np.sin(roll)[:,None]
    r = np.stack([forward,c*up+k*side,c*side-k*up],axis=-1)
    return p,r


class Rig:
    def __init__(self):
        self.names = ['spine.%02d'%i for i in range(COUNT+1)]
        self.parents = [-1]+list(range(COUNT))
        self.pivots = [np.array([-LENGTH*u,0.,0.]) for u in station]
        self.controls = []
        def joint(name,parent,pivot,action,*args):
            self.parents.append(parent)
            self.pivots.append(np.array(pivot,dtype=float))
            self.names.append(name)
            self.controls.append((action,args))
            return len(self.names)-1
        self.head = joint('skull',0,(0,0,0),'look')
        self.jaw = joint('mandible',self.head,(.48,-.075,0),'bite')
        self.eyes,self.limbs,self.hair,self.fins = {},{},{},{}
        for sign in (-1,1):
            self.eyes[sign] = joint('eye.%s'%sign,self.head,(.76,.16,sign*.354),'eye',sign)
            for kind in ('whisker','mane'):
                bones = []
                for i in range(7 if kind=='whisker' else 5):
                    v = i/(7 if kind=='whisker' else 5)
                    anchor = hair_path(kind,v,sign)
                    bones.append(joint('%s.%s.%s'%(kind,sign,i),
                                       bones[-1] if i else self.head,anchor,kind,i,sign))
                self.hair[kind,sign] = bones
            for base in (12,35):
                limb = []
                for j,a in enumerate(leg_path(base,sign)[:-1]):
                    limb.append(joint('claw.%s.%s.%s'%(base,sign,j),
                                      limb[-1] if limb else base,a,'leg',base,sign,j))
                self.limbs[base,sign] = limb
        for i in (4,8,13,19,24,29,34,39,44,48,52):
            self.fins[i] = joint('dorsal.%d'%i,i,(-LENGTH*i/COUNT,.34*diameter(i/COUNT),0),'fin',i)
        self.tail = []
        for i in range(5):
            self.tail.append(joint('fluke.%d'%i,self.tail[-1] if i else COUNT,
                                   (-LENGTH-.35*i,0,0),'tail',i))
        self.pivots = np.asarray(self.pivots)

    def pose(self,t,armor):
        p,r = motion(t,armor)
        follow = springs(t)
        out = np.tile(np.eye(4),(len(self.names),1,1))
        out[:COUNT+1,:3,:3] = r
        out[:COUNT+1,:3,3] = p-np.einsum('nij,nj->ni',r,self.pivots[:COUNT+1])
        turn = float(guide(float(distance(t)),1)[0])
        a = pulse(t,4.7,6.4,7.7,9.5)
        b = pulse(t,13.25,14.9,16.4,18.3)
        bite = pulse(t,19.85,21.23,21.78,22.37)
        spread = a*.8+b*.95+bite
        stroke = t*2.12
        for j,(kind,args) in enumerate(self.controls,COUNT+1):
            if kind=='look':
                rot = rotation(.072*math.sin(stroke),-.75*turn,
                               .08*math.sin(stroke+1.3)+.19*bite-.18*pulse(t,21.8,22.38,22.7,23.12))
            elif kind=='bite':
                rot = rotation(z=-.06-.12*armor-.51*bite-.28*b-.17*a-.028*math.sin(stroke))
            elif kind=='eye':
                rot = rotation(y=-1.1*float(guide(float(distance(t+.16)),1)[0]))
            elif kind=='leg':
                base,sign,i = args
                v = t*2.12+sign*.87-(2.6 if base==35 else .38)-.27*i
                reach = (.22+.62*spread+.10*math.sin(v))
                z = [.37*reach,-.40*reach,.56*reach,-.31*reach,.21*reach][i]
                if base==12:
                    z -= [1.06,-.85,1.17,.08,.3][i]*bite
                rot = rotation(-sign*[.46,.11,.09,-.14,.12][i]*reach,
                               sign*.13*math.sin(v),z+.105*math.sin(v))
            elif kind in ('whisker','mane'):
                i,sign = args
                amp = .12 if kind=='whisker' else .085
                v = stroke*1.54-.81*i+.61*sign
                rot = rotation(.045*math.cos(v)+.3*follow[i,4],
                               amp*math.cos(v)-.41*follow[i,0],
                               amp*math.sin(v)+.025*sign+.38*follow[i,1])
            elif kind=='fin':
                i, = args
                v = stroke-.14*i
                rot = rotation(.22*math.sin(v)+.64*follow[i//9,4],
                               .07*math.tanh(5*turn),.1*math.sin(v-.6)-.16*spread)
            else:
                i, = args
                v = stroke-6.1-.55*i
                rot = rotation(.045*math.sin(v)+.31*follow[i,4],
                               .105*math.sin(v)-.48*follow[i,2],
                               .101*math.cos(v)+.48*follow[i,3])
            pivot = self.pivots[j]
            out[j] = out[self.parents[j]]@transform(pivot-rot@pivot,rot)
        return out


def hair_path(kind,v,sign):
    if kind=='whisker':
        return (1.36-3.62*v,-.055-.40*np.sin(v*5.7)-.46*v,
                sign*(.19+.97*np.sin(v*2.35)+.16*np.sin(v*7)))
    return (.32-2.6*v,.23+.29*np.sin(5.95*v)+.22*v,sign*(.27+.58*v))


def leg_path(base,sign):
    x = -LENGTH*base/COUNT
    offsets = [(0,-.11,.32),(-.54,-.57,.57),
               (-.32,-.96,.69),(-.72,-1.10,.72),(-.94,-1.09,.73),(-1.19,-1.17,.75)]
    if base==35:
        offsets = [(0,-.07,.31),(.28,-.54,.51),(-.39,-.78,.60),
                   (-.55,-1.03,.65),(-.85,-1.04,.68),(-1.08,-1.11,.70)]
    return np.array([(x+dx,y,sign*z) for dx,y,z in offsets])
