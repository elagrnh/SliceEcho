"""Parallel-beam tomography of a small, entirely mathematical phantom."""
from math import cos, sin, pi, sqrt, floor
from random import Random

N = 96
D = 144
DEFAULTS = dict(views=36, noise=2, ramp=100)
# center x/y, radii, additive intensity
OBJECTS = [(0,0,36,44,.85), (0,0,33,40,-.48), (-14,1,10,19,-.27),
           (14,1,10,19,-.27), (0,21,6,6,.49), (0,21,3,3,-.24),
           (-2,-9,5,7,.28), (15,-4,4,4,.34), (11,29,4,3,.18)]
AXIS = [i-(N-1)/2 for i in range(N)]


def phantom():
    return [[sum(v for cx,cy,a,b,v in OBJECTS if ((x-cx)/a)**2+((y-cy)/b)**2 <= 1)
             for x in AXIS] for y in AXIS]


def project(c, s):
    """Analytic chord integrals of axis-aligned ellipses."""
    line = [0.] * D
    for cx,cy,a,b,v in OBJECTS:
        radius = sqrt((a*c)**2+(b*s)**2)
        mid = cx*c+cy*s+D/2
        for k in range(max(0, int(mid-radius)), min(D,int(mid+radius)+1)):
            u = (k-mid)/radius
            line[k] += 2*a*b*v/radius * sqrt(max(0,1-u*u))
    return line


def filter_line(line, strength):
    # Discrete ramp impulse response plus a tunable blend of adjacent samples.
    coeff = [(j, -1/(pi*j)**2) for j in range(1, D, 2)]
    out = []
    for i, v in enumerate(line):
        acc = v/4
        for j, scale in coeff:
            if i>=j:
                acc += scale*line[i-j]
            if i+j<D:
                acc += scale*line[i+j]
        out.append(acc)
    w = (100-strength)/400
    return [(1-2*w)*v+w*(out[max(i-1,0)]+out[min(i+1,D-1)]) for i,v in enumerate(out)]


def run(views, noise, ramp):
    rng = Random(31)
    source = phantom()
    sino, recon = [], [[0.]*N for _ in range(N)]
    for k in range(views):
        c, s = cos(k*pi/views), sin(k*pi/views)
        line = [v+rng.gauss(0,noise/10) for v in project(c,s)]
        sino.append(line)
        g = filter_line(line, ramp)
        offsets = [x*c+D/2 for x in AXIS]
        for y, row in zip(AXIS, recon):
            shift = y*s
            for i,base in enumerate(offsets):
                p = base+shift
                j = floor(p)
                row[i] += (g[j]+(p-j)*(g[j+1]-g[j]))*pi/views
    error = sum((x-y)**2 for a,b in zip(source,recon) for x,y in zip(a,b))
    return dict(source=source, sino=sino, recon=recon,
                metrics=[views, D, round(sqrt(error)/N,4)])


def rows(data):
    yield 'x', 'y', 'reference', 'reconstruction'
    for j, (a,b) in enumerate(zip(data['source'], data['recon'])):
        for i, (x,y) in enumerate(zip(a,b)):
            yield i, j, round(x,5), round(y,5)
