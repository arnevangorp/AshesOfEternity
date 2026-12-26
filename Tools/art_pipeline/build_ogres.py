"""Ironfang ogres, second pass: chunky pixels (one sprite pixel = 2 game pixels), elbows, many frames, own moves per ogre.
Usage: python build_ogres.py [raider|brute|palace|gorath]"""
from paths import *
import sys, json, math, pickle, os
from multiprocessing import Pool
from px import *
import build_figs as BF
from build_figs import Fig, compose, dimmed
from rigs import R
S = 8          # hires pixels per game pixel
CH = 2         # game pixels per sprite pixel
D = BF.D
# joints in game pixels inside the cropped figure: shoulder, elbow, hand
J = {
 'ogre_raider_down': dict(L=((7,16),(5,30),(5,42)), R=((30,19),(34,31),(32,42)), eyes=[(7,3),(10,3)], tusk=[(7,5),(10,5)], mouth=[(8,5),(9,5)], brow=[(7,2),(8,2),(9,2),(10,2)]),
 'ogre_raider_up': dict(L=((7,19),(4,31),(5,42)), R=((30,16),(34,30),(32,42))),
 'ogre_raider_right': dict(N=((8,17),(8,30),(9,42)), eyes=[(8,3)], tusk=[(8,5)], mouth=[(7,5)], brow=[(8,2),(7,2)]),
 'ogre_brute_down': dict(L=((12,20),(7,36),(8,54)), R=((46,23),(52,37),(50,54)), eyes=[(12,3),(16,3)], tusk=[(12,5),(16,5)], mouth=[(13,5),(14,5),(15,5)], brow=[(12,2),(13,3),(15,3),(16,2)]),
 'ogre_brute_up': dict(L=((13,23),(7,37),(8,54)), R=((48,20),(53,36),(52,54))),
 'ogre_brute_right': dict(N=((13,20),(13,36),(18,54)), eyes=[(13,3)], tusk=[(13,5),(13,6)], mouth=[(12,6)], brow=[(13,2),(12,2)]),
 'ogre_palace_down': dict(L=((14,22),(9,41),(9,62)), R=((60,28),(66,42),(64,62)), eyes=[(16,3),(20,3)], tusk=[(16,5),(20,5)], mouth=[(17,6),(18,6),(19,6)], brow=[(16,2),(17,3),(19,3),(20,2)]),
 'ogre_palace_up': dict(L=((14,28),(8,42),(9,62)), R=((59,22),(66,42),(64,62))),
 'ogre_palace_right': dict(N=((18,22),(19,41),(25,61)), eyes=[(15,3)], tusk=[(15,5),(15,6)], mouth=[(14,6)], brow=[(15,2),(14,2)]),
 'gorath_down': dict(L=((18,30),(11,53),(14,82)), R=((77,30),(84,53),(82,82)), eyes=[(22,8),(26,8)], tusk=[(22,10),(26,10)], mouth=[(23,10),(24,10),(25,10)], brow=[(22,7),(23,7),(25,7),(26,7)]),
 'gorath_up': dict(L=((18,30),(11,53),(14,82)), R=((77,30),(84,53),(82,82))),
 'gorath_right': dict(N=((22,32),(26,53),(32,84)), eyes=[(19,7)], tusk=[(19,9),(20,9)], mouth=[(18,9)], brow=[(19,6),(18,6)]),
}
def simplify(n, k):
    idx, m, rgb, L = D[n]; im = rgb[idx].astype(np.uint8)
    im = cv2.bilateralFilter(im, 9, 28, 9); p = Pal(im, m, k)
    # fewer colours need more contrast to stay readable on stone floors
    L2 = p.L.copy(); L2[:, 0] = np.clip(38+(L2[:, 0]-30)*1.32, 9, 88); L2[:, 1:] *= 1.22; p.rgb = (np.clip(cv2.cvtColor(L2[None].astype(np.float32), cv2.COLOR_LAB2RGB)[0], 0, 1)*255).round().astype(np.uint8); src = p.L.copy(); p.L = L2
    ex = np.array([(226,186,96), (214,198,168), (34,24,36), (52,40,48)], np.uint8)   # eye, tusk, mouth, brow
    p.rgb = np.vstack([p.rgb, ex]); p.L = np.vstack([p.L, lab(ex[None])[0]]); base = k
    q = Pal.__new__(Pal); q.L = src; q.rgb = p.rgb[:base]; i = q.idx(im).astype(np.uint8)
    B = S*CH
    for j, key in enumerate(('eyes', 'tusk', 'mouth', 'brow')):
        for (x, y) in J[n].get(key, []):
            b = np.zeros_like(m); b[y*B:(y+1)*B, x*B:(x+1)*B] = True; i[b & m] = base + j
    return i, m, p.rgb, p.L
class Ogre(Fig):
    def __init__(s, n, k, pad):
        D2 = dict(D); D2[n] = simplify(n, k); BF.D = D2; s.pad = pad; super().__init__(n); BF.D = D
        s.view = n.rsplit('_', 1)[1]; j = J[n]; r = s.r
        if s.view != 'right':   # keep the filled-in torso only around the shoulders
            sy = max(j['L'][0][1], j['R'][0][1]); s.under &= (np.arange(s.H*S)[:, None] < (sy+s.h*.1+s.oy)*S)
        for a, part in (('L', 'armL'), ('R', 'armR'), ('N', 'armN')):
            if a in j:
                y = j[a][1][1]; yy = np.arange(s.H*S)[:, None]; m = s.parts[part]
                s.parts['u'+a] = m & (yy < (y+s.oy+2.5)*S); s.parts['f'+a] = m & (yy >= (y+s.oy-2.5)*S)
def _pads(s):
    big = s.h; mx = s.pad[0]; mt = s.pad[1]; s.W = (s.w+2*mx+3)//4*4; s.H = (s.h+mt+8+3)//4*4; s.ox = (s.W-s.w)//2//2*2; s.oy = s.H-8-s.h
    s.oy = s.oy//2*2; s.ground = s.oy+s.h
# Fig asks for its canvas here
_src = open(os.path.join(HERE, 'build_figs.py')).read()
if 'getattr(s,"pad"' not in _src: raise SystemExit('build_figs.py is too old')
BF._pads = _pads
Z = (0, 0, 1, 1, 0)     # arm: outward angle, elbow bend, upper length, forearm size, punch toward facing
DEF = dict(L=Z, R=Z, N=(0,0,1,1,0), F=(0,0,1,1,0), bx=0, by=0, lean=0, hx=0, hy=0, ha=0, lL=0, lR=0, sq=1, wide=0, belly=0, near=(0,0,0), far=(0,0,0), dim=0, armback=0)
def P(**k): d = dict(DEF); d.update(k); return d
def mix(a, b, t):
    o = {}
    for k in a: o[k] = tuple(x+(y-x)*t for x, y in zip(a[k], b[k])) if isinstance(a[k], tuple) else a[k]+(b[k]-a[k])*t
    return o
def seq(n, keys, ease=True):
    ks = sorted(keys); out = []
    for i in range(n):
        a = max([k for k in ks if k <= i], default=ks[0]); b = min([k for k in ks if k >= i], default=ks[-1])
        t = 0 if a == b else (i-a)/(b-a); t = t*t*(3-2*t) if ease else t
        out.append(mix(keys[a], keys[b], t))
    return out
def ev(v): return int(round(v/2))*2       # keep whole sprite pixels
def render(f, q):
    p = f.parts; r = f.r; h = f.h; hip = r['hip']; view = f.view; lay = []; anc = {}
    drop = (h-hip)*(1-q['sq']); by = ev(q['by']+drop); bx = ev(q['bx']); root = (f.w/2, hip)
    B3 = np.vstack([f.M(root, q['lean'], bx, by), [0, 0, 1]])
    def ch(A, par=B3): return (par @ np.vstack([A, [0, 0, 1]]))[:2]
    side = view == 'right'; dk = f.dark[f.idx]
    def arm(a, ix, par=B3):
        o, e, us, fs, pu = q[a]; key = 'N' if side else a; sh, el, hd = J[f.n][key]
        if not side:
            sg = -1 if a == 'L' else 1
            if view == 'down': o += (-14-o)*pu; e += (12-e)*pu; us += (.86-us)*pu; fs += (1.28-fs)*pu
            else: o += (158-o)*pu; e += (0-e)*pu; us += (.8-us)*pu; fs += (.9-fs)*pu
            A = f.M(sh, sg*o, 0, 0, 1, us); Eb = f.M(el, -sg*e, 0, 0, fs, fs)
        else:
            A = f.M(sh, o, 0, 0, 1, us); Eb = f.M(el, e, 0, 0, fs, fs)
        A = ch(A, par); E2 = ch(Eb, np.vstack([A, [0, 0, 1]]))
        anc[a] = [round(v, 1) for v in f.pt(E2, hd)]
        return [(p['f'+key], ix, E2), (p['u'+key], ix, A)]
    if side:
        off = f.M((0, 0), 0, ev(f.w*.16), -2); back = B3 @ np.vstack([off, [0, 0, 1]])
        lay += arm('F', dk, back)
        piv = r['pLeg']; kn = r['knee']; lm = p['leg']; ys = np.arange(f.H*S)[:, None]; up = lm & (ys < (kn+1.5+f.oy)*S); lo = lm & (ys >= (kn-1.5+f.oy)*S)
        for w, ix in ((q['far'], dk), (q['near'], f.idx)):
            th, sh_, ly = w; A = f.M(piv, th, bx*.5, by+ly) if q['sq'] >= .99 else f.M((piv[0], h), 0, bx*.5+th*.12, 0, 1, q['sq'])
            K = f.M((piv[0], kn), sh_ if q['sq'] >= .99 else 0); lay += [(lo, ix, ch(K, np.vstack([A, [0, 0, 1]]))), (up, ix, A)]
    else:
        for a, k, sg in (('legL', 'lL', -1), ('legR', 'lR', 1)):
            if q['by'] < 0 or q['lean']: lay.append((p[a], dk, f.M((0, h), 0, 0, -5-ev(q[k]))))   # fills the hip when the body rises
            lay.append((p[a], f.idx, f.M((f.w/2+sg*f.w*.2, h), 0, sg*ev(q['wide']), -ev(q[k]), 1+.12*(1-q['sq']), q['sq'])))
        if q['armback'] > .5 or (view == 'up' and (q['L'][4] > .4 or q['R'][4] > .4)):
            lay = arm('L', f.idx)+arm('R', f.idx)+lay
    bm = f.under | p['body']; yy = np.arange(f.H*S)[:, None]; low = yy >= (hip+f.oy)*S
    by_ = 1+q['belly']*.03
    if q['sq'] < 1:
        lay.append((bm & low, f.uidx, f.M((0, h), 0, bx, 0, 1, q['sq']))); lay.append((bm & ~low, f.uidx, B3[:2]))
    else: lay.append((bm, f.uidx, ch(f.M((f.w/2, hip), 0, 0, 0, by_, 1))))
    H = ch(f.M(r['pH'], q['ha'], ev(q['hx']), ev(q['hy']))); lay.append((p['head'], f.idx, H)); anc['H'] = [round(v, 1) for v in f.pt(H, r['pH'])]
    if side: lay += arm('N', f.idx)
    elif 'L' not in anc: lay += arm('L', f.idx)+arm('R', f.idx)
    I, M = compose(f, lay); M[f.ground*S:] = False
    out = down(I.astype(np.int32), M, S*CH, f.pal, .46)
    # drop single floating pixels
    a = out[..., 3] > 0; lb, c = ndi.label(a, np.ones((3, 3))); sz = ndi.sum(a, lb, range(1, c+1)); keep = np.zeros(c+1, bool); keep[1:] = np.array(sz) > 5; out[~keep[lb]] = 0
    if q['dim'] > 0: out = dimmed(out, q['dim'], None)
    return out, anc
# ------------------------------------------------------------------ motion libraries
def legs(i, n, amp, bend, lift):   # side walk cycle: (thigh, shin, lift) for near and far
    def one(t):
        t %= 1; th = amp*math.cos(2*math.pi*t); fwd = math.sin(2*math.pi*t) < 0
        return (th, -bend*max(0, math.sin(2*math.pi*(t-.5)))-4, -lift*max(0, math.sin(2*math.pi*(t-.5))))
    return one(i/n), one(i/n+.5)
def walk(n, lift, swing, sway, bob, amp, bend):
    fr, sd = [], []
    for i in range(n):
        t = i/n; s_ = math.sin(2*math.pi*t); b = bob*abs(math.cos(2*math.pi*t))
        fr.append(P(by=b, bx=-sway*s_, lL=lift*max(0, s_), lR=lift*max(0, -s_), L=(6+swing*-s_, 14, 1, 1+.06*s_, 0), R=(6+swing*s_, 14, 1, 1-.06*s_, 0), hy=(1.2 if abs(s_) < .5 else 0), lean=-s_*1.5))
        a, c = legs(i, n, amp, bend, lift*.7); sd.append(P(by=b, near=a, far=c, N=(-a[0]*.9, 18, 1, 1, 0), F=(-c[0]*.9, 18, 1, 1, 0), lean=-3, hy=(1.2 if abs(s_) < .5 else 0)))
    return fr, sd
def idle(n, arm=3, belly=0, head=2):
    fr, sd = [], []
    for i in range(n):
        s_ = .5-.5*math.cos(2*math.pi*i/n); l = .5-.5*math.cos(2*math.pi*(i-1)/n)
        fr.append(P(by=2*s_, hy=-head*l+head*.5*s_, belly=belly*l, L=(arm*l, 6+4*l, 1, 1, 0), R=(arm*l, 6+4*l, 1, 1, 0)))
        sd.append(P(by=2*s_, hy=-head*l+head*.5*s_, belly=belly*l, N=(-arm*l, 8+4*l, 1, 1, 0), F=(3+arm*l, 10, 1, 1, 0)))
    return fr, sd
def st(o, c): return dict(near=(o, -6, 0), far=(-c, -10, 0))   # planted fighting stance for the side view
def hurt():
    return seq(3, {0: P(bx=-4, lean=5, ha=10, L=(34, 20, 1, 1, 0), R=(34, 20, 1, 1, 0)), 2: P(bx=-2, lean=2, ha=4, L=(14, 16, 1, 1, 0), R=(14, 16, 1, 1, 0))}), seq(3, {0: P(bx=-4, lean=9, ha=10, N=(-34, 30, 1, 1, 0), F=(20, 30, 1, 1, 0)), 2: P(bx=-2, lean=4, N=(-12, 16, 1, 1, 0))})
def fall(n, breath, sq, arms, head, wide=0, lean=0, sidelean=-10, side_arm=None):
    """n frames of going down, then a breathing loop. arms = final front pose of L and R"""
    side_arm = side_arm or (14, 20, 1, 1, 0)
    e1, s1 = P(sq=sq, L=arms[0], R=arms[1], hy=head, ha=7, lean=lean, wide=wide, dim=1), P(sq=sq, N=side_arm, F=side_arm, hy=head, ha=-10, lean=sidelean, dim=1)
    k = n-1; fr = seq(n, {0: P(bx=-2, lean=4, ha=8, L=(30, 20, 1, 1, 0), R=(30, 20, 1, 1, 0)), k//2: P(sq=(1+sq)/2+.1, by=0, L=(20, 10, 1, 1, 0), R=(20, 10, 1, 1, 0), hy=2, ha=-5, dim=.3), k: e1}); sd = seq(n, {0: P(bx=-2, lean=8, ha=8, N=(-25, 20, 1, 1, 0)), k//2: P(sq=(1+sq)/2+.1, N=(30, 10, 1, 1, 0), F=(20, 10, 1, 1, 0), hy=2, lean=-4, dim=.3), k: s1})
    for i in range(breath):
        t = .5-.5*math.cos(2*math.pi*i/breath); fr.append(mix(e1, dict(e1, by=2, hy=head+2), t)); sd.append(mix(s1, dict(s1, by=2, hy=head+2), t))
    return fr, sd
def raider():
    m = {}
    m['idle'] = idle(6, 5, 0, 2); m['walk'] = walk(8, 6, 16, 2, 2, 30, 50)
    g = (24, 62, .9, 1, 0)                                    # fists up
    m['jab'] = (seq(10, {0: P(L=g, R=g, sq=.95), 2: P(L=g, R=(46, 80, .85, 1, 0), lean=-4, sq=.92), 3: P(L=g, R=(0, 0, 1, 1, 1), lean=5, by=3, bx=-2), 4: P(L=g, R=(0, 0, 1, 1, 1), lean=5, by=4, bx=-2), 5: P(L=(46, 80, .85, 1, 0), R=g, lean=4, sq=.92), 6: P(L=(0, 0, 1, 1, 1), R=g, lean=-5, by=3, bx=2), 7: P(L=(0, 0, 1, 1, 1), R=g, lean=-5, by=4, bx=2), 9: P(L=(8, 14, 1, 1, 0), R=(8, 14, 1, 1, 0))}),
                seq(10, {0: P(N=(20, 100, 1, 1, 0), F=(40, 80, 1, 1, 0), **st(12, 12)), 2: P(N=(-40, 110, 1, 1, 0), F=(50, 70, 1, 1, 0), lean=4, **st(12, 14)), 3: P(N=(86, 4, 1.05, 1.1, 0), F=(10, 100, 1, 1, 0), lean=-9, bx=4, **st(24, 20)), 4: P(N=(86, 4, 1.05, 1.1, 0), F=(10, 100, 1, 1, 0), lean=-9, bx=4, **st(24, 20)), 5: P(N=(40, 90, 1, 1, 0), F=(-30, 100, 1, 1, 0), lean=-2, **st(16, 14)), 6: P(N=(0, 110, 1, 1, 0), F=(88, 2, 1.05, 1.1, 0), lean=-12, bx=6, **st(26, 22)), 7: P(N=(0, 110, 1, 1, 0), F=(88, 2, 1.05, 1.1, 0), lean=-12, bx=6, **st(26, 22)), 9: P(N=(6, 20, 1, 1, 0), F=(10, 20, 1, 1, 0), **st(8, 8))}))
    fl = P(L=(58, 30, 1, 1, 0), R=(58, 30, 1, 1, 0), by=6, lL=8, lR=2, lean=4, hy=2); fs = P(N=(70, 20, 1, 1, 0), F=(100, 10, 1, 1, 0), lean=-34, bx=6, near=(-34, -10, -2), far=(-14, -44, -4), ha=16)
    m['tackle'] = (seq(9, {0: P(), 3: P(sq=.68, L=(-10, 30, 1, 1, 0), R=(-10, 30, 1, 1, 0), hy=2), 4: fl, 6: dict(fl, lL=2, lR=8), 8: P(sq=.82, L=(30, 10, 1, 1, 0), R=(30, 10, 1, 1, 0))}), seq(9, {0: P(), 3: P(sq=.7, N=(-46, 20, 1, 1, 0), F=(-30, 20, 1, 1, 0), lean=-10), 4: fs, 6: dict(fs, near=(-20, -30, -4), far=(-34, -8, -2)), 8: P(sq=.84, N=(40, 10, 1, 1, 0), F=(30, 10, 1, 1, 0), lean=-4)}))
    m['throw'] = (seq(11, {0: P(), 3: P(sq=.6, L=(0, 0, 1, 1, 0), R=(-4, 0, 1.05, 1, 0), hy=2, ha=6), 6: P(R=(150, 10, 1, 1, 0), L=(30, 20, 1, 1, 0), lean=-6, ha=-4), 7: P(R=(160, -10, 1, 1, 0), L=(36, 20, 1, 1, 0), lean=-8), 8: P(R=(0, 0, 1, 1, 1), L=(40, 10, 1, 1, 0), lean=8, by=4), 10: P(R=(4, 10, 1, 1, 0), L=(10, 10, 1, 1, 0), lean=3)}), seq(11, {0: P(), 3: P(sq=.62, N=(20, 0, 1.05, 1, 0), F=(10, 0, 1, 1, 0), lean=-18, ha=-6), 6: P(N=(-160, 0, 1, 1, 0), F=(60, 10, 1, 1, 0), lean=10, **st(16, 10)), 7: P(N=(-170, -10, 1, 1, 0), F=(70, 10, 1, 1, 0), lean=12, **st(20, 10)), 8: P(N=(-290, 10, 1.05, 1, 0), F=(-20, 10, 1, 1, 0), lean=-14, bx=4, **st(26, 24)), 10: P(N=(-350, 10, 1, 1, 0), F=(0, 10, 1, 1, 0), lean=-4, **st(12, 12))}))
    m['hurt'] = hurt(); m['down'] = fall(7, 6, .46, [(34, -6, 1, 1, 0), (-8, 60, .9, 1, 0)], 4, lean=5, side_arm=(30, 10, 1, 1, 0))
    return m
def brute():
    m = {}
    m['idle'] = idle(8, 4, 1.6, 2); m['walk'] = walk(10, 6, 12, 4, 2, 24, 40)
    m['sweep'] = (seq(12, {0: P(), 4: P(L=(-46, 70, 1, 1, 0), R=(24, 20, 1, 1, 0), lean=-8, bx=4, sq=.94), 5: P(L=(-50, 74, 1, 1, 0), R=(26, 20, 1, 1, 0), lean=-9, bx=4, sq=.92), 7: P(L=(74, -6, 1.08, 1.15, 0), R=(-16, 40, 1, 1, 0), lean=9, bx=-4, by=2), 8: P(L=(92, -8, 1.08, 1.12, 0), R=(-20, 40, 1, 1, 0), lean=11, bx=-4, by=2), 11: P(L=(20, 10, 1, 1, 0), lean=3)}),
                  seq(12, {0: P(), 4: P(N=(-70, 30, 1, 1, 0), F=(30, 40, 1, 1, 0), lean=9, bx=-4, **st(10, 14)), 5: P(N=(-78, 30, 1, 1, 0), F=(34, 40, 1, 1, 0), lean=10, bx=-4, **st(12, 14)), 7: P(N=(70, -6, 1.08, 1.15, 0), F=(-20, 20, 1, 1, 0), lean=-10, bx=6, **st(24, 20)), 8: P(N=(104, -6, 1.08, 1.1, 0), F=(-30, 20, 1, 1, 0), lean=-10, bx=6, **st(24, 20)), 11: P(N=(20, 10, 1, 1, 0), **st(8, 8))}))
    up = P(L=(150, -24, 1, 1.05, 0), R=(150, -24, 1, 1.05, 0), by=-2, hy=-2, lean=0)
    dn = P(L=(0, 0, 1, 1, 1), R=(0, 0, 1, 1, 1), sq=.62, hy=2, by=2)
    us = P(N=(168, 10, 1, 1.05, 0), F=(160, 10, 1, 1.05, 0), lean=8, by=-2, **st(10, 10)); ds = P(N=(62, -10, 1.05, 1.1, 0), F=(70, -10, 1.05, 1.1, 0), lean=-26, sq=.72, bx=4, ha=10)
    m['pound'] = (seq(15, {0: P(), 2: P(sq=.88, L=(20, 0, 1, 1, 0), R=(20, 0, 1, 1, 0)), 5: up, 7: dict(up, by=-4, hy=-4), 8: mix(up, dn, .55), 9: dn, 11: dict(dn, by=2, sq=.66), 14: P(sq=.95)}), seq(15, {0: P(), 2: P(sq=.88, N=(-20, 0, 1, 1, 0)), 5: us, 7: dict(us, lean=12, by=-4), 8: mix(us, ds, .55), 9: ds, 11: dict(ds, sq=.76), 14: P(sq=.95)}))
    # bull rush: 3 wind-up frames then a 6-frame run loop
    w = lambda i: (P(sq=.8, lean=0, hy=6, ha=0, L=(40, 60, 1, 1, 0), R=(40, 60, 1, 1, 0), lL=[0, 8, 2][i], by=[0, 2, 2][i]), P(sq=.84, lean=-20, ha=-8, hy=2, N=(-30, 60, 1, 1, 0), F=(-20, 60, 1, 1, 0)))
    run_f, run_s = [], []
    for i in range(6):
        s_ = math.sin(2*math.pi*i/6); a, c = legs(i, 6, 38, 60, 6); run_f.append(P(by=4+2*abs(s_), hy=6, bx=-3*s_, lean=-3*s_, lL=10*max(0, s_), lR=10*max(0, -s_), L=(44+16*s_, 70, 1, 1.05, 0), R=(44-16*s_, 70, 1, 1.05, 0))); run_s.append(P(by=2+2*abs(s_), lean=-26, ha=-4, hy=2, near=a, far=c, N=(-a[0]*1.2, 70, 1, 1, 0), F=(-c[0]*1.2, 70, 1, 1, 0)))
    m['bull_ready'] = ([w(i)[0] for i in (0, 1, 2, 0, 1, 2)], [w(i)[1] for i in (0, 1, 2, 0, 1, 2)]); m['bull_run'] = (run_f, run_s)
    dz = []; dzs = []
    for i in range(8): c, s_ = math.cos(2*math.pi*i/8), math.sin(2*math.pi*i/8); dz.append(P(lean=5*s_, bx=4*s_, hx=4*c, ha=12*s_, hy=2, sq=.9, L=(18+10*s_, 0, 1, 1, 0), R=(18-10*s_, 0, 1, 1, 0))); dzs.append(P(lean=6*s_, bx=4*s_, ha=12*s_, hx=2*c, sq=.9, N=(10*s_, 0, 1, 1, 0), F=(-10*s_, 0, 1, 1, 0)))
    m['dizzy'] = (dz, dzs)
    m['hurt'] = hurt(); m['down'] = fall(8, 8, .36, [(16, -10, 1, 1, 0), (16, -10, 1, 1, 0)], 4, wide=6, side_arm=(-14, -6, .95, 1, 0), sidelean=6)
    return m
def palace():
    m = {}
    m['idle'] = idle(8, 3, .6, 2); m['walk'] = walk(10, 8, 8, 4, 4, 22, 36)
    gd = P(L=(4, 122, .9, 1.08, 0), R=(4, 122, .9, 1.08, 0), sq=.86, hy=4); gs = P(N=(48, 92, 1, 1.05, 0), F=(56, 96, 1, 1.05, 0), sq=.9, lean=-6, hy=2)
    m['guard'] = (seq(5, {0: P(), 3: gd, 4: gd}), seq(5, {0: P(), 3: gs, 4: gs})); m['guard_hit'] = (seq(4, {0: dict(gd, bx=-4, by=2), 3: gd}), seq(4, {0: dict(gs, bx=-6, lean=2), 3: gs}))
    m['uppercut'] = (seq(11, {0: gd, 2: P(sq=.66, R=(-10, 10, 1, 1.1, 0), L=(10, 110, .9, 1, 0), lean=-6), 3: P(sq=.64, R=(-14, 10, 1, 1.1, 0), L=(10, 110, .9, 1, 0), lean=-7), 5: P(R=(-170, 30, 1.1, 1.2, 0), L=(30, 40, 1, 1, 0), lean=8, by=-6, hy=-2), 7: P(R=(-172, 20, 1.1, 1.15, 0), L=(34, 30, 1, 1, 0), lean=9, by=-4), 10: P(sq=.95)}), seq(11, {0: gs, 2: P(sq=.68, N=(-30, 40, 1, 1.1, 0), F=(40, 90, 1, 1, 0), lean=-12), 3: P(sq=.66, N=(-36, 40, 1, 1.1, 0), F=(40, 90, 1, 1, 0), lean=-13), 5: P(N=(130, 40, 1.1, 1.2, 0), F=(-20, 30, 1, 1, 0), lean=6, bx=6, by=-6, **st(20, 24)), 7: P(N=(150, 30, 1.1, 1.15, 0), F=(-26, 30, 1, 1, 0), lean=10, bx=4, by=-4, **st(18, 24)), 10: P(sq=.95)}))
    m['stomp'] = (seq(14, {0: P(), 4: P(lL=18, lean=8, bx=4, L=(50, 20, 1, 1, 0), R=(36, 20, 1, 1, 0), hy=-2), 6: P(lL=22, lean=10, bx=4, by=-2, L=(60, 20, 1, 1, 0), R=(44, 20, 1, 1, 0), hy=-2), 7: P(sq=.8, bx=-4, lean=-4, L=(24, 10, 1, 1, 0), R=(24, 10, 1, 1, 0), hy=4), 10: P(sq=.84, bx=-4, lean=-3, hy=2, L=(20, 10, 1, 1, 0), R=(20, 10, 1, 1, 0)), 13: P()}), seq(14, {0: P(), 4: P(near=(66, -70, -2), far=(-4, -4, 0), lean=9, N=(-30, 30, 1, 1, 0), F=(50, 30, 1, 1, 0)), 6: P(near=(74, -70, -4), far=(-4, -4, 0), lean=12, N=(-40, 30, 1, 1, 0), F=(60, 30, 1, 1, 0)), 7: P(near=(26, -8, 0), far=(-22, -14, 0), by=6, lean=-12, bx=4, N=(30, 20, 1, 1, 0), F=(-20, 20, 1, 1, 0)), 10: P(near=(24, -8, 0), far=(-22, -14, 0), by=4, lean=-9, bx=4, N=(20, 20, 1, 1, 0)), 13: P()}))
    m['hook'] = (seq(12, {0: P(), 4: P(R=(74, 40, 1, 1, 0), L=(16, 90, .9, 1, 0), lean=-8, bx=-4, sq=.94), 5: P(R=(80, 40, 1, 1, 0), L=(16, 90, .9, 1, 0), lean=-9, bx=-4, sq=.92), 7: P(R=(-34, 26, 1.05, 1.25, 0), L=(26, 60, 1, 1, 0), lean=9, bx=4, by=4), 8: P(R=(-44, 30, 1.05, 1.2, 0), L=(28, 60, 1, 1, 0), lean=10, bx=4, by=4), 11: P()}), seq(12, {0: P(), 4: P(N=(-64, 70, 1, 1, 0), F=(50, 80, 1, 1, 0), lean=8, bx=-4, **st(10, 14)), 5: P(N=(-70, 70, 1, 1, 0), F=(50, 80, 1, 1, 0), lean=9, bx=-4, **st(12, 14)), 7: P(N=(84, 6, 1.08, 1.2, 0), F=(0, 90, 1, 1, 0), lean=-12, bx=8, **st(28, 22)), 8: P(N=(90, 6, 1.08, 1.15, 0), F=(0, 90, 1, 1, 0), lean=-12, bx=8, **st(28, 22)), 11: P(**st(6, 6))}))
    m['hurt'] = hurt(); m['down'] = fall(9, 8, .44, [(2, -4, 1, 1, 0), (2, -4, 1, 1, 0)], 6, side_arm=(24, -10, 1, 1, 0), sidelean=-14)
    return m
def gorath():
    m = {}
    m['idle'] = idle(10, 3, .6, 2); m['walk'] = walk(12, 8, 10, 4, 4, 24, 36)
    a = P(R=(84, 50, 1, 1, 0), L=(20, 70, .95, 1, 0), lean=-7, bx=-4, sq=.94); b = P(R=(-40, 20, 1.05, 1.25, 0), L=(50, 40, 1, 1, 0), lean=8, bx=4, by=4); c = P(L=(-40, 20, 1.05, 1.25, 0), R=(50, 40, 1, 1, 0), lean=-8, bx=-4, by=4)
    up = P(L=(152, -22, 1, 1.05, 0), R=(152, -22, 1, 1.05, 0), by=-4, hy=-2); dn = P(L=(0, 0, 1, 1, 1), R=(0, 0, 1, 1, 1), sq=.66, hy=4, by=2)
    a2 = P(N=(-70, 70, 1, 1, 0), F=(40, 80, 1, 1, 0), lean=8, bx=-4, **st(10, 14)); b2 = P(N=(84, 4, 1.08, 1.2, 0), F=(-30, 70, 1, 1, 0), lean=-10, bx=8, **st(26, 20)); c2 = P(F=(90, 4, 1.08, 1.2, 0), N=(-40, 60, 1, 1, 0), lean=-14, bx=10, **st(18, 26)); u2 = P(N=(168, 10, 1, 1.05, 0), F=(160, 10, 1, 1.05, 0), lean=9, by=-4, **st(10, 10)); d2 = P(N=(60, -10, 1.05, 1.1, 0), F=(68, -10, 1.05, 1.1, 0), lean=-26, sq=.74, bx=6, ha=10)
    m['combo'] = (seq(20, {0: P(), 3: a, 4: a, 6: b, 7: b, 9: c, 10: c, 13: up, 14: dict(up, by=-6), 15: mix(up, dn, .6), 16: dn, 18: dict(dn, sq=.7), 19: P(sq=.86)}), seq(20, {0: P(), 3: a2, 4: a2, 6: b2, 7: b2, 9: c2, 10: c2, 13: u2, 14: dict(u2, lean=12), 15: mix(u2, d2, .6), 16: d2, 18: dict(d2, sq=.78), 19: P(sq=.88)}))
    cr = P(sq=.58, L=(30, -10, 1, 1, 0), R=(30, -10, 1, 1, 0), hy=4); tu = P(L=(120, -10, 1, 1, 0), R=(120, -10, 1, 1, 0), lL=16, lR=10, by=-4, hy=-2); cs = P(sq=.62, N=(-60, 0, 1, 1, 0), F=(-50, 0, 1, 1, 0), lean=-16); ts = P(near=(50, -80, 0), far=(20, -80, 0), N=(140, 10, 1, 1, 0), F=(130, 10, 1, 1, 0), lean=-10)
    m['leap'] = (seq(8, {0: P(), 3: cr, 4: cr, 5: mix(cr, tu, .8), 6: tu, 7: dict(tu, lL=10, lR=16)}), seq(8, {0: P(), 3: cs, 4: cs, 5: mix(cs, ts, .6), 6: ts, 7: dict(ts, near=(40, -90, 0))}))
    m['land'] = (seq(8, {0: dict(dn, sq=.5), 1: dict(dn, sq=.54), 4: dict(dn, sq=.62), 7: P()}), seq(8, {0: dict(d2, sq=.56), 1: dict(d2, sq=.6), 4: dict(d2, sq=.7), 7: P()}))
    f0 = P(R=(160, -20, 1.05, 1.15, 0), L=(26, 60, 1, 1, 0), lean=-7, by=-4); f1 = P(R=(0, 0, 1, 1.05, 1), L=(40, 30, 1, 1, 0), sq=.62, lean=8, hy=4); g0 = P(N=(172, 10, 1.05, 1.15, 0), F=(30, 70, 1, 1, 0), lean=10, by=-4, **st(12, 12)); g1 = P(N=(52, -8, 1.1, 1.15, 0), F=(-40, 40, 1, 1, 0), lean=-28, sq=.7, bx=6, ha=12)
    m['fissure'] = (seq(15, {0: P(), 4: f0, 6: dict(f0, by=-6), 7: mix(f0, f1, .6), 8: f1, 11: dict(f1, sq=.66), 14: P(sq=.92)}), seq(15, {0: P(), 4: g0, 6: dict(g0, lean=13), 7: mix(g0, g1, .6), 8: g1, 11: dict(g1, sq=.74), 14: P(sq=.92)}))
    r0 = P(L=(-10, 90, 1, 1, 0), R=(-10, 90, 1, 1, 0), sq=.8, hy=6); ro = [P(L=(70+4*(i % 2), -30, 1, 1.05, 0), R=(70+4*(i % 2), -30, 1, 1.05, 0), hy=-4+2*(i % 2), bx=2*(i % 2), ha=0, belly=2) for i in range(2)]; r1 = P(N=(40, 90, 1, 1, 0), F=(40, 90, 1, 1, 0), sq=.84, lean=-12, hy=2); rs = [P(N=(-60-4*(i % 2), -20, 1, 1, 0), F=(70, -20, 1, 1, 0), lean=10, ha=16, hy=-2+2*(i % 2), bx=2*(i % 2)) for i in range(2)]
    m['roar'] = (seq(5, {0: P(), 3: r0, 4: r0})+[ro[i % 2] for i in range(8)]+seq(3, {0: ro[0], 2: P()}), seq(5, {0: P(), 3: r1, 4: r1})+[rs[i % 2] for i in range(8)]+seq(3, {0: rs[0], 2: P()}))
    m['spin'] = ([P(L=(84, -4, 1.05, 1.1, 0), R=(84, -4, 1.05, 1.1, 0), lL=4, by=2), P(L=(90, -4, 1.05, 1.1, 0), R=(80, -4, 1.05, 1.1, 0), lR=4, by=2)], [P(N=(84, 0, 1.05, 1.15, 0), F=(-84, 0, 1.05, 1.1, 0), by=2, near=(16, -10, 0), far=(-16, -10, 0)), P(N=(92, 0, 1.05, 1.15, 0), F=(-76, 0, 1.05, 1.1, 0), by=2, near=(-12, -10, 0), far=(16, -10, 0))])
    m['hurt'] = hurt(); m['down'] = fall(11, 10, .48, [(4, -4, 1, 1, 0), (-6, 70, .92, 1, 0)], 8, lean=4, side_arm=(30, -10, 1, 1, 0), sidelean=-14)
    return m
FALL = dict(ogre_raider=7, ogre_brute=8, ogre_palace=9, gorath=11)   # frames of 'down' before the breathing loop starts
LOOPS = ('idle', 'walk', 'bull_run', 'bull_ready', 'dizzy', 'spin')
FPS = dict(idle=7, walk=11, down=11, bull_run=14, bull_ready=8, dizzy=10, spin=16)
CFG = {'ogre_raider': (raider, 14, (34, 26)), 'ogre_brute': (brute, 15, (46, 40)), 'ogre_palace': (palace, 15, (44, 44)), 'gorath': (gorath, 16, (60, 52))}
_f = {}
def job(a):
    n, k, pad, q = a
    if n not in _f: _f[n] = Ogre(n, k, pad)
    f = _f[n]; o, anc = render(f, q); return o, {x: [(v[0]-(f.ox+f.w/2)), (v[1]-f.ground)] for x, v in anc.items()}, ((f.ox+f.w/2)/CH, f.ground/CH), (f.w, f.h)
def pack(b, frames, loops, fps, anchors, foot, size, out, pixel):
    """frames: {(anim, dir): [rgba]} with a common canvas and foot point"""
    order = list(frames); H, W = frames[order[0]][0].shape[:2]; ims = [i for k in order for i in frames[k]]; a = np.any([i[..., 3] > 0 for i in ims], 0)
    xs = np.where(a.any(0))[0]; ys = np.where(a.any(1))[0]; hw = int(max(foot[0]-xs[0], xs[-1]+1-foot[0]))+1; x0 = int(foot[0])-hw; y0 = ys[0]; y1 = min(H, int(foot[1])+2); w, h = hw*2, y1-y0
    cols = max(1, min(4096//w, 16)); rows = -(-len(ims)//cols); sh = np.zeros((rows*h, cols*w, 4), np.uint8); subs = []; an = []; i = 0; meta = dict(id=b, pixel=pixel, frame=[int(w), int(h)], foot=[int(hw), int(foot[1])-int(y0)], body=[int(v) for v in size], hover=0, fall=FALL.get(b, 0), directions=[], anchors={})
    for (name, d) in order:
        fr = []
        for im in frames[(name, d)]:
            cx, cy = i % cols*w, i//cols*h; p = np.zeros((h, w, 4), np.uint8); sx = max(0, x0); ex = min(W, x0+w); p[:, sx-x0:ex-x0] = im[y0:y1, sx:ex]; sh[cy:cy+h, cx:cx+w] = p
            subs.append(f'[sub_resource type="AtlasTexture" id="f{i}"]\natlas = ExtResource("1")\nregion = Rect2({cx}, {cy}, {w}, {h})\n'); fr.append('{\n"duration": 1.0,\n"texture": SubResource("f%d")\n}' % i); i += 1
        an.append('{\n"frames": [%s],\n"loop": %s,\n"name": &"%s_%s",\n"speed": %.1f\n}' % (', '.join(fr), 'true' if name in loops else 'false', name, d, fps.get(name, 12)))
        if d not in meta['directions']: meta['directions'].append(d)
        if anchors: meta['anchors'][f'{name}_{d}'] = [{k: [round(float(v[0]), 1), round(float(v[1]), 1), 0] for k, v in x.items()} for x in anchors[(name, d)]]
    os.makedirs(out, exist_ok=True); Image.fromarray(sh).save(f'{out}/{b}.png'); json.dump(meta, open(f'{out}/{b}.json', 'w'), separators=(',', ':'))
    rel = 'res://'+os.path.relpath(f'{out}/{b}.png', GAME).replace(os.sep, '/')
    open(f'{out}/{b}_frames.tres', 'w').write('[gd_resource type="SpriteFrames" load_steps=%d format=3]\n\n[ext_resource type="Texture2D" path="%s" id="1"]\n\n%s\n[resource]\nanimations = [%s]\n' % (len(subs)+2, rel, '\n'.join(subs), ', '.join(an)))
    # preview: one row per animation and direction
    n = max(len(frames[k]) for k in order); pv = Image.new('RGBA', (n*w, len(order)*h), (74, 72, 92, 255))
    for r, k in enumerate(order):
        for c, im in enumerate(frames[k]): pv.alpha_composite(Image.fromarray(im[y0:y1]), (c*w-x0, r*h)) if x0 <= 0 else pv.alpha_composite(Image.fromarray(im[y0:y1, x0:x0+w].copy()), (c*w, r*h))
    pv.convert('RGB').save(f'{VIEW}/{b}_anims.png')
    return sh.shape, len(ims), (w, h), [f'{a}_{d}' for a, d in order]
if __name__ == '__main__':
    pick = sys.argv[1] if len(sys.argv) > 1 else ''
    with Pool(2) as pool:
        for b, (fn, k, pad) in CFG.items():
            if pick not in b: continue
            m = fn(); jobs = []; idx = []
            for d in ('down', 'right', 'up'):
                for name, (fr, sd) in m.items():
                    for q in (sd if d == 'right' else fr): jobs.append((f'{b}_{d}', k, pad, q)); idx.append((name, d))
            res = pool.map(job, jobs, chunksize=8); hh = max(r[0].shape[0]-r[2][1] for r in res); up = max(r[2][1] for r in res); hw = max(max(r[2][0], r[0].shape[1]-r[2][0]) for r in res); frames, anch = {}, {}
            for (key, (im, an, ft, sz)) in zip(idx, res):
                c = np.zeros((int(up+hh)+1, int(hw*2)+4, 4), np.uint8); y = int(round(up-ft[1])); x = int(round(hw+1-ft[0])); c[y:y+im.shape[0], x:x+im.shape[1]] = im; frames.setdefault(key, []).append(c); anch.setdefault(key, []).append(an)
            size = (max(r[3][0] for r in res), max(r[3][1] for r in res))
            print(b, pack(b, frames, LOOPS, FPS, anch, (hw+1, up), size, f'{GAME}/assets/characters/enemies/{b}', CH))
