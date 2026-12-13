"""Animation helpers. World coordinates in 720-space. Times in source frames."""
from pathlib import Path
import numpy as np
from functools import lru_cache
import math
ROOT=Path(__file__).resolve().parent
ASSETS=ROOT/'assets'
TRACKS=ROOT/'tracks'
def sat(t):
    return min(1.,max(0.,t))
def ramp(t,a,b):
    return sat((t-a)/(b-a))
def smooth(t,a,b):
    v=ramp(t,a,b)
    return v*v*(3.-2.*v)
def mix(a,b,i):
    return (1-i)*np.asarray(a)+i*np.asarray(b)
def line(t,*xy):
    return float(np.interp(t,xy[::2],xy[1::2]))
def kf(t,table,linear=False):
    """Cubic Hermite between nonuniform key times with one-sided endpoints."""
    x=np.asarray(table,float)
    # Callers may extrapolate returned corners. Never mutate a cached endpoint.
    if t<=x[0,0]:return x[0,1:].copy()
    if t>=x[-1,0]:return x[-1,1:].copy()
    a=np.searchsorted(x[:,0],t)-1; b=a+1
    i=max(0,a-1);j=min(len(x)-1,b+1)
    d=x[b,0]-x[a,0]; f=(t-x[a,0])/d
    v=x[a,1:]; w=x[b,1:]
    if linear: return mix(v,w,f)
    m=(w-x[i,1:])*d/(x[b,0]-x[i,0])
    n=(x[j,1:]-v)*d/(x[j,0]-x[a,0])
    return v+f*(m+f*(3*(w-v)-2*m-n+f*(2*(v-w)+m+n)))
@lru_cache(None)
def track(name):
    data=np.loadtxt(TRACKS/(name+'.csv'),delimiter=',',skiprows=1,ndmin=2)
    data.flags.writeable=False
    return data
def at(t,name,linear=False):
    return kf(t,track(name),linear)
def rgb(col):
    return tuple(np.clip(np.rint(col),0,255).astype(int).tolist())
def rng(seed):
    return np.random.default_rng(seed)
