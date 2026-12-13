"""Subtle stock grain, optical falloff and chromatic fringing at full exposure."""
from gfx import *

# Separate exposures for the side bevel, gate fringe and horizontal frame edge.
# Left and right never darken by the same amount during the opening.
GATE = [(1472, .04,.08,.04,.15),
        (1474, .45,.31,.14,.26),
        (1476, .88,.65,.89,.94),
        (1479, .92,.92,.84,.96),
        (1485, .97,1.,.9,.94),
        (1490,1.06,1.03,1.22,1.09),
        (1498,1.04,.97,.84,.85),
        (1503,1.05,.97,.77,.81),
        (1515,1.04,.99,.84,.84),
        (1532,1.03,1.02,1.14,1.15),
        (1541,1.01,1.01,.94,.96),
        (1546,1.04,1.02,1.31,1.22),
        (1557,1.,1.02,.91,.94),
        (1566,1.02,1.01,.94,.94),
        (1578,1.06,1.01,1.02,.96),
        (1582,1.11,1.,1.23,1.1),
        (1591,1.07,1.,.97,.99),
        (1602,1.09,1.01,1.16,1.14),
        (1614,1.07,1.01,1.09,.96),
        (1628,1.03,1.,.95,.92)]

def gate(im,t,s):
    if t<=1472:return
    left,right,top,bottom=kf(t,GATE)
    # Width is expressed on the 720 plane. Keep the coloured row at 1440.
    y=(np.arange(720*s,dtype='f')[:,None]+.5)/s-360.
    z=np.clip((np.abs(y)-34.)/175.,0.,1.)**1.53
    x=(np.arange(6*s,dtype='f')[None,:]+.5)/s
    rim=np.exp(-.5*(x/.55)**2)
    chroma=1./(1.+np.exp((x-1.96)/.31))
    tail=np.exp(-.5*((x-2.88)/.89)**2)
    fringe=(.342+.116*z)*chroma+.142*tail
    d=im[:,:6*s]
    a=1.-np.float32(.32*left)*rim
    d[:,:,0]=np.uint8(np.clip(d[:,:,0]*(a-fringe*left)+.5,0,255))
    v=np.float32(.026*left)*chroma
    for i in [1,2]:
        d[:,:,i]=np.uint8(np.clip(d[:,:,i]*(a+v)+.5,0,255))
    d=im[:,-1:-6*s-1:-1]
    a=1.-np.float32(.405*right)*rim
    for i in [0,2]:
        d[:,:,i]=np.uint8(np.clip(d[:,:,i]*(a-.033*chroma)+.5,0,255))
    d[:,:,1]=np.uint8(np.clip(d[:,:,1]*(a-right*(.313*chroma+.061*z*chroma+.073*tail))+.5,0,255))
    for d,exposure in [(im[:6*s],top),(im[-1:-6*s-1:-1],bottom)]:
        d[:]=np.uint8(np.clip(d*(1.-np.float32(.321*exposure)*rim.T[:,:,None])+.5,0,255))

@lru_cache(12)
def cloud(seed):
    return rng(170491+seed).standard_normal((68,68),dtype='f')
@lru_cache(2)
def dust(seed):
    return rng(202917+seed).standard_normal((321,321),dtype='f')
def develop(im,t,s):
    # Two independent grain scales. The coarse component stays almost stationary
    # while the text holds. Short bright pulses introduce fine dust.
    if t<=1351:return im
    sigma=line(t,1351,0.,1355,.5,1360,.78,1375,1.,1386,.92,1395,.64,1404,.84,
            1409,.41,1428,.33,1437,.44,1445,.21,1452,.59,1456,.13,1468,.25,
            1473,1.,1475,.75,1478,.68,1484,.84,1490,.67,1499,.61,1502,.75,
            1506,.75,1517,.9,1519,.63,1527,.77,1532,.48,1543,.5,1545,1.33,
            1546,.46,1553,.57,1555,1.1,1557,.7,1560,1.32,1562,.77,1565,1.,
            1573,.78,1578,1.,1579,.46,1581,.49,1585,.82,1590,1.05,
            1596,.88,1602,.88,1609,.64,1615,.72,1628,.67)
    u=line(t,1351,0.,1386,21.,1429,42.,1464,57.,1490,72.,1494,73.,1499,74.,
           1501,75.,1504,75.,1518,81.,1531,82.3,1544,83.,1546,85.,1552,85.1,
           1567,92.,1576,95.,1578,95.,1584,97.,1593,99.,1609,105.,1618,106.,1628,106.51)
    k=int(u); a=u-k; weight=1./math.sqrt((1.-a)**2+a*a)
    noise=cv.addWeighted(cloud(k),sigma*(1.-a)*weight,cloud(k+1),sigma*a*weight,0)
    n=size(noise,720*s,mode=cv.INTER_CUBIC)
    if 1499<t<1505.5:
        opacity=line(t,1499,0.,1500,1.66,1501,1.48,1504,1.48,1505,.57,1505.5,0.)
        n+=np.float32(opacity)*size(dust(1),720*s,mode=cv.INTER_CUBIC)
    if t<1475:
        n*=np.minimum(1.,im[:,:,1]*.039)
    im=cv.add(im,alpha3(np.int16(np.round(n))),dtype=cv.CV_8U)
    gate(im,t,s)
    return im
