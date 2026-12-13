"""Chinese lettering on the upper edge of the portrait."""
from gfx import *
from scenes.botany import *
def headings(im,t,s,H):
    if t<1288 or t>1355:return
    import zh
    data=[('却',140,1289,1327),('只',242,1298,1331),('留给',344,1304,1332.55),('我',542,1314,1336.65)]
    row=frame(1,0,(800,126),4)
    for i,(word,x,arrival,depart) in enumerate(data):
        if t<arrival-.7 or t>depart+17.5:continue
        v=line(t-depart,0,1.,2,.965,3,.927,5,.80,8,.527,11,.276,13,.122,15,.023,17,0.)
        f=t-arrival
        y=line(f,-1,5,0,-16,1,-36,2,-51,3,-61,4,-69,5,-75,6,-79,7,-82,8,-84,10,-86.5,14,-88.6)
        if i==3:y-=line(f,0,0,1,1,3,7,7,12,14,12)
        text=zh.fit(word,78*len(word),74)
        aa=mul(text,v)
        layer=cv.merge((aa,aa,aa,aa))
        place(row,layer,x,round(y+126))
    draw_layer(im,row,H,s,offset=(0,126),bounds=(0,-126,800,0))
