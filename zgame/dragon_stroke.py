"""Approved G41 curves. Combat and the isolated study use the same 90 links."""
import numpy as np

KNOTS = [(0,-178,209),(.55,-70,139),(.94,-36,68),(1.29,6,194),(1.85,163,318),
         (2.23,287,324),(2.48,373,388),(2.72,487,568),(2.84,554,508),
         (3.08,637,210),(3.4,692,151),(4.65,869,143)]


def ease(x,a,b):
    u=np.clip((x-a)/(b-a),0,1)
    return u*u*(3-2*u)


def yaw(x):
    return (-.94*np.exp(-((x+155)/63)**2)+.74*np.exp(-((x+318)/83)**2)
            -.55*np.exp(-((x+489)/83)**2)+.53*ease(x,-63,5)-4.23*ease(x,-23,344)
            +.96*ease(x,305,530)-.77*ease(x,540,808)+.47*ease(x,845,1100))


def soft(x,w):
    return np.where(x < -w,0,np.where(x>w,x,(x+w)**2/(4*w)))


TIMING=[[0,0,1],[1.65,1.65,1],[2.12,2.04,.73],[2.44,2.22,.48],[2.77,2.43,.86],[2.98,2.65,1.29],[3.16,2.90,1.38],[3.36,3.15,1.06],[3.64,3.38,.72],[4.16,3.85,1],[4.96,4.65,1]]

def drive(t,knots):
    k=np.array(knots)
    i=np.searchsorted(k[1:,0],t)
    l,a,x=k[i].T
    r,b,y=k[i+1].T
    u=(t-l)/(r-l)
    return a+(b-a)*ease(u,0,1)+(r-l)*u*(1-u)*((1-u)*x-u*y)


RELEASE=3.16
HZ = 120
LINKS = 90
STEP = 5.
LENGTH = STEP * LINKS
KINDS = ('normal', 'heavy', 'execution')
# G32F travel through the pass. Continue through the return instead of
# parking the nose over the blade's pivot. The final knots are the exit coast.
TRAVEL = [*KNOTS[:6], (2.48,358,299), (2.72,436,343), (3.08,535,205),
          (3.50,618,200), (4.20,740,153), (5.90,1020,190)]
HEAVY_LEAD = [(0.,0.,1.), (1.65,1.65,1.), (2.4,2.12,.58), (2.89,2.61,1.11),
              (3.32,3.09,1.), (4.96,4.65,1.), (6.2,5.89,1.)]
# Local bend coefficients from Leviathan-G32F-Spine, in the original order.
SHAPE = [-.7754,.1361,.3638,-.7324,.3545,.9606,.1091,-.6114,.177,
         .229,-.1451,-.9659,-.7774,-.3853,-.7187,-.2508,-.3126,-.0197]


def course(s, kind):
    flank = .23 if kind == 'execution' else 0.
    approach = yaw(s) + flank * np.exp(-((s+12)/95)**2)
    turn = ease(s,243,438)
    exit_yaw = .28-1.06*ease(s,444,680)+1.30*ease(s,685,942)
    if kind == 'normal':
        # The contact sweep passes nearer the mark than the ranged throw.
        exit_yaw += .30*ease(s,287,424)*(1-ease(s,444,558))
    return approach*(1-turn)+turn*exit_yaw


def follow(travel, kind):
    # Only the nose reads the course. Append once and never edit a past point.
    arc = np.arange(-800,1351)
    path = np.r_[0j, np.cumsum(np.exp(1j*course(arc[:-1]+.5,kind)))]
    path += 398+358j-path[800]
    seed = path[:np.searchsorted(arc,travel[0])]
    points = np.r_[seed,np.interp(travel,arc,path)]
    distances = np.r_[0.,np.cumsum(abs(np.diff(points)))]
    return np.interp(distances[len(seed):,None]-np.arange(LINKS+1)*STEP,distances,points)


def flex(q, d):
    # G32F distal recoil with its mean turn removed.
    u = np.clip((d-280)/170,0,1)
    w = q-128*(u-.65)
    weight = ease(d,280,335)
    kick = (.67*ease(w,375,516)-1.48*ease(w,516,716)+.24*ease(w,716,773))*weight
    kick += .27*ease(u,.68,1)*(ease(q,471,522)*(1-ease(q,531,579))
                              +.97*ease(q,645,699)*(1-ease(q,699,747)))
    return kick-kick.sum(1,keepdims=True)/weight.sum()*weight


def bend(clock, q, d, reference):
    # Local angular offsets only. Neither the mark nor a blade endpoint is an IK goal.
    p = q-d
    corr = sum(np.exp(-((p+180-i*80)/93)**2)*(v+(SHAPE[i+9]-v)*ease(d,290,450))
               for i,v in enumerate(SHAPE[:9]))*ease(d,70,275)
    wave = 352*(clock-2.17)-209*soft(clock-2.585,.19)-32*soft(clock-3.26,.30)
    m = wave-d+16*ease(d,80,130)*(1-ease(d,145,260))
    local = yaw(p)+.76*corr
    local += (-1.68-local)*ease(m,0,89)
    local += (.16-local)*ease(m,82,165)
    local += flex(q,d)+.44*ease(d,80,226)*ease(clock,2.39,2.9)
    load = ease(d,24,87)*ease(clock-d/1100,2.043,2.39)
    recover = ease(clock-d/900,2.71,3.94)
    return (local-reference)*load*(1-recover)


def study(kind, *, combat=False):
    heavy = kind != 'normal'
    duration = 4.96 if heavy else 4.65
    seconds = np.arange(round((duration+1.2)*HZ)+1)/HZ
    if combat and heavy:
        seconds[379] = RELEASE
    clock = drive(seconds,HEAVY_LEAD) if heavy else seconds
    beat = drive(np.minimum(seconds,duration),TIMING) if heavy else seconds
    q = drive(np.minimum(beat,4.65),KNOTS)
    travel = drive(clock,TRAVEL)
    trail = follow(travel,kind)
    d = (np.arange(LINKS)+.5)*STEP
    reference = course(travel[:,None]-d,kind)
    offsets = bend(clock[:,None],q[:,None],d,reference)
    angles = np.angle(-np.diff(trail,axis=1))+offsets
    # Spread tight curls across adjacent links without moving the nose.
    angles = np.unwrap(angles,axis=1)
    kernel = np.hanning(21)
    kernel /= kernel.sum()
    smooth = np.array([np.convolve(a,kernel,'valid')
                       for a in np.pad(angles,((0,0),(10,10)),mode='edge')])
    angles += (smooth-angles)*ease(d,0,35)*ease(clock[:,None]-d/1100,2.06,2.4)*(1-ease(clock[:,None],3.5,4.35))
    spine = trail[:,:1]-STEP*np.cumsum(np.exp(1j*angles),axis=1)
    spine = np.column_stack((trail[:,0],spine))
    # Right-bank approach in the linked study. This transform is fixed from
    # the pre-roll. The attack is measured on the resulting tail, never fitted.
    if kind == 'execution':
        spine,trail = (800-z.conjugate() for z in (spine,trail))
    return seconds,spine,trail


def target(kind):
    return {'normal':665+381j, 'heavy':805+263j, 'execution':-4+301j}[kind]
