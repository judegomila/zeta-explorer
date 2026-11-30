"""Rails library (python-flint, midpoint arithmetic at high precision; not interval-certified).
Conventions of MODEL.md: Xi(z) = xi(1/2 + i z); E_a(z) = X(z + i a); for real t, E_a(t) = A_a(t) - i B_a(t),
A_a(t) = Re xi(1/2 + a + i t), B_a(t) = Im xi(1/2 + a + i t).
Three functions X: 'xi' ; 'dh' (Davenport-Heilbronn, even real entire) ; 'disp' (xi with the zeros g1, g2 replaced by the
quadruple +-g* +- i b, g* = (g1+g2)/2, b = 0.2)."""
import sys
from flint import acb, arb, ctx, dirichlet_char
PREC = 400
ctx.prec = PREC
def setprec(p):
    global PREC
    PREC = p; ctx.prec = p
I = acb(0, 1)
def mid(x):
    if isinstance(x, acb): return acb(x.real.mid(), x.imag.mid())
    return x.mid()
def C(x): return x if isinstance(x, acb) else acb(x)
def xi(s):
    s = C(s); PI = arb.pi()
    return s*(s-1)/2 * (-(s/2)*PI.log()).exp() * (s/2).gamma() * s.zeta()
def Xi(z): return xi(arb(1)/2 + I*C(z))
CHI = dirichlet_char(5, 2); CHIB = dirichlet_char(5, 3)
def Lam(s, ch):
    s = C(s); PI = arb.pi()
    return (-(s+1)/2*(PI/5).log()).exp() * ((s+1)/2).gamma() * ch.l(s)
_cache = {}
def _sqe():
    k = ('sqe', ctx.prec)
    if k not in _cache:
        s0 = acb(arb('0.3'), arb('1.7'))
        _cache[k] = (Lam(s0, CHI)/Lam(1-s0, CHIB)).sqrt()
    return _cache[k]
def Zc(z): return Lam(arb(1)/2 + I*C(z), CHI)/_sqe()
def Xdh(z):
    z = C(z); return (Zc(z) + Zc(-z))/arb(2).sqrt()
G1 = arb('14.134725141734693790457251983562470270784257115699243175685567460149963429809256764949010393171561012779202971548797436766142691469882254582505363239447137780413381237205970549621955865860200555566725836010773700205410982661507542780517442591306254481978651072304938725629738321577420395215725674809332140034990468034346267314420920377385487141378317356396995365428113079680531491688529067820822980492643386667346233200787587617920056048680543568014444246510655975686659032286865105448594443206240727270320942745222130487487209241238514183514605427901524478338354254533440044879368067616973008190007313938549837362150130451672696838920039176285123212854220523969133425832275335164060169763527563758969537674920336127209259991730427075683087951184453489180086300826483125169112710682910523759617977431815170713545316775495153828937849036474709727019948485532209253574357909226125247736595518016975233461213977316005354125926747455725877801472609830808978600712532087509395997966660675378381214891908864977277554420656532052405')
G2 = arb('21.022039638771554992628479593896902777334340524902781754629520403587598586068890799713658514180151419533725473642475891383865068603731321262118821624375741669256544711844071194031306725646227792614887337435552059123953613003618256727061701323271941919205669865')
GS = (G1 + G2)/2
BD = arb('0.2')
def Xdisp(z):
    z = C(z); z2 = z*z
    num = (z2 - (acb(GS) + I*BD)**2) * (z2 - (acb(GS) - I*BD)**2)
    den = (z2 - G1*G1) * (z2 - G2*G2)
    return Xi(z) * num / den
FUNCS = {'xi': Xi, 'dh': Xdh, 'disp': Xdisp}
def gl(n):
    k = ('gl', n, ctx.prec)
    if k not in _cache:
        _cache[k] = [arb.legendre_p_root(n, j, weight=True) for j in range(n)]
    return _cache[k]
def panel_nodes(lo, hi, n):
    """yield (t, w) with arb midpoints on [lo, hi]"""
    h = (hi - lo)/2; c = (hi + lo)/2
    return [((c + h*x).mid(), (h*w).mid()) for x, w in gl(n)]
def dX(X, z, hbits=110):
    h = arb(2)**(-hbits)
    return mid((X(z + h) - X(z - h))/(2*h))
def s40(x):
    return arb(x).mid().str(42, radius=False) if not isinstance(x, acb) else (x.real.mid().str(42, radius=False), x.imag.mid().str(42, radius=False))
