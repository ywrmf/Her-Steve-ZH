"""The serif bitmap alphabet and text planes in the dark orchard."""
from gfx import *
import zh
TRANSLATION={'dead':'心如','inside':'死灰','solo':'我','just':'只','wanna':'想感受','feel':'自己','small':'还活着',
             'with':'有','you':'你','im':'我','alive':'才活着'}
@lru_cache(None)
def alpha(word):
    return zh.mask(TRANSLATION[word])
FADE={
'with':[1155,0,1159,36,1162,67,1164,81,1167,101,1173,125,1182,164,1189,181,1191,180,1195,153,1202,101,1213,112,1219,114,1229,155,1237,144,1246,116,1254,92,1261,89],
'you':[1167,0,1170,31,1175,108,1179,148,1183,165,1188,179,1196,183,1200,158,1206,104,1221,111,1231,163,1236,158,1243,141,1249,120,1257,91],
'im':[1180,0,1184,85,1188,150,1193,178,1197,185,1201,175,1208,108,1218,112,1233,112,1244,165,1252,131,1261,92],
'alive':[1197,0,1199,81,1202,114,1205,145,1209,172,1217,181,1222,168,1231,151,1240,131,1247,117,1254,102,1259,93]}
def letters(im,t,s,key):
    a=alpha(key)
    route=track('word_'+key)
    corners=at(t,'word_'+key).reshape(4,2)
    if t>route[-1,0]:
        velocity=(route[-1,1:]-route[-3,1:]).reshape(4,2)/(route[-1,0]-route[-3,0])
        corners=corners+velocity*(t-route[-1,0])
    # Keep the same plane normal and ease the width toward square Han characters.
    top=np.linalg.norm(corners[1]-corners[0]); height=np.linalg.norm(corners[3]-corners[0])
    ratio=np.clip(height*len(TRANSLATION[key])/max(1,top),.65,1.55)
    mid=np.array([corners[:2].mean(0)]*2+[corners[2:].mean(0)]*2)
    corners=mid+(corners-mid)*ratio
    if key not in FADE:
        factor={'dead':1.38,'inside':1.32,'solo':1.44,'wanna':1.12,'small':1.15}.get(key,1.04)
        corners=corners.mean(0)+(corners-corners.mean(0))*factor
        if key=='inside':corners+=[-45.,-47.]
    if key in FADE:
        if t<FADE[key][0] or t>FADE[key][-2]:return
        v=line(t,*FADE[key])
        b=im[-1,-1].astype(float)
        b=np.array([b[0],float(np.median(im[::64,::64,1])),b[2]])
        if v<=b[1]:return
        final=rgb([v-line(t,1165,1,1173,6,1187,22,1203,31,1215,47,1240,38,1257,29),v,
                   v-line(t,1165,3,1173,8,1187,27,1203,38,1215,55,1240,43,1257,30)])
        strength=1.
    else:
        if key=='dead':
            frac=line(t,1051,0.,1052,.053,1054,.11,1057,.19,1060,.31,1065,.55,1069,.752,1074,1.)
            if frac<1.:
                a=a.copy()
                a[:,round(frac*a.shape[1]):]=0
        if key=='inside':
            frac=ramp(t,1085,1120)
            if frac<1.:
                a=a.copy()
                a[:,round(frac*a.shape[1]):]=0
        final=(198,191,184)
        strength=line(t,1136,1,1147,.965,1155,.907,1163,.71,1179,0)
        if key in ['dead','inside']:
            strength*=ramp(t,1169,1157)
    # Only project the occupied part of the word plane
    l,b=np.maximum(np.floor(corners.min(0)-3),0).astype(int)
    r,d=np.minimum(np.ceil(corners.max(0)+3),720).astype(int)
    if r<=l or d<=b:return
    part=im[b*s:d*s,l*s:r*s]
    mask=warp(a,corners-[l,b],s,(r-l,d-b))
    if key in FADE:
        if key=='alive':
            mask=blur(mask,s*line(t,1198,1.6,1208,.5,1219,.7,1235,1.4,1260,1.8))
            strength*=line(t,1200,1,1215,1.,1230,.92,1241,.82,1257,.79)
        else:
            mask=blur(mask,s*line(t,1190,.52,1217,.85,1243,1.65))
            if key in ('with','you','im'):
                # Before the calligraphic overlay arrives, the older words come back into focus.
                strength*=line(t,1192,1.,1202,.92,1210,.99,1220,1.,1230,.98,1245,.94,1256,1.)
    if key not in FADE:
        # Sharp, intermittent facets at the edges. Keep the wood visible around them.
        erosion=smooth(t,1082,1102)*smooth(t,1179,1159)
        if erosion>0:
            shadow=cv.erode(mask,np.ones((max(1,1+s),max(1,1+s)),'uint8'))
            mask=over(mask,shadow,.08*erosion)
    if strength<1:mask=mul(mask,strength)
    if key=='dead' and t<1084:
        # negative lettering inside the disappearing pale arm
        v=np.minimum(1.,np.maximum(0.,(part[:,:,1].astype('f')-57.)/34.))
        col=np.uint8(np.float32(final)+(np.float32([36,22,15])-final)*v[:,:,None])
    else:col=np.broadcast_to(np.uint8(final),part.shape).copy()
    part[:]=over(part,col,mask)
def under(im,t,s):
    for key,(a,b) in {'dead':(1084,1169),'inside':(1086,1169),'solo':(1118,1175),'just':(1123,1177),
           'wanna':(1127,1179),'feel':(1136,1179),'small':(1140,1179)}.items():
        if a<=t<b:letters(im,t,s,key)
    for k in FADE:
        if FADE[k][0]<=t<=FADE[k][-2]:letters(im,t,s,k)
