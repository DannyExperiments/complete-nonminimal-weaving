"""Data obtained from the exact boundary symbol in the paper."""
from math import cos, pi, sin

title = "A phase confined to the right half-plane"
subtitle = "The weighted Fourier basis"
formula = "g = exp(i(π − θ − sin θ)/2)"
notes = [
    "Each teal point gives the real and imaginary",
    "parts of g at one angle. The grey grid marks",
    "the plane where its real part vanishes.",
    "",
    "Inside the arc the real part is positive.",
    "Orthogonality in any weaving would force",
    "the integral of Re(g)|h|² to vanish.",
    "",
    "Removing the weighted zero mode from the",
    "half-line weaving would require h = c/a.",
    "Here |1/a|² grows like 1/|θ| near zero,",
    "so only c = 0 belongs to L²."
]
alt = "A teal curve indexed by angle has positive real part along its interior. Its two excluded endpoint limits meet the plane of zero real part."
lines = []
dots = []
labels = []
for x in (-1.4, -.7, 0, .7, 1.4):
    lines.append(('grid', [(x,0,-1), (x,0,1)]))
for z in (-1, -.5, 0, .5, 1):
    lines.append(('grid', [(-1.4,0,z),(1.4,0,z)]))
lines.append(('axis',[(-1.4,0,0),(-1.4,1.05,0)]))
curve=[]
for j in range(193):
    t=2*pi*j/192
    phase=(pi-t-sin(t))/2
    curve.append((1.4*(t/pi-1),cos(phase),sin(phase)))
lines.append(('curve',curve))
dots.extend([('open',curve[0]),('open',curve[-1]),('focus',curve[96])])
labels=[('θ → 0',curve[0],-2,-16),('θ → 2π',curve[-1],-4,10),('g = 1',curve[96],6,-18),('Re(g)',(-1.4,1.05,0),0,8)]
