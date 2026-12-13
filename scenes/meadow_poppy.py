"""Three open poppies in the foreground, drawn petal by petal in canvas units."""
from .meadow_brush import *

# Name, closed outline, front lip (x, inner y, outer y), spreading creases
# (Bézier from the heart, shadow weight), impasto accents (x,y,rx,ry,angle,light).
# Coordinates below are relative to the 720-unit design; transforms are applied
# after painting so widths of the bristle marks follow the blossom.
COROLLAS={
    'east':(
        (511,508,140,125),
        'M445 489 C446 484 452 484 455 480 C455 470 462 464 473 463 Q478 454 491 449 '
        'Q500 445 503 447 Q512 444 522 447 C535 445 551 447 551 458 C566 459 579 472 570 492 '
        'Q583 493 580 504 Q585 515 576 525 C574 534 560 546 552 547 Q556 561 535 566 '
        'Q520 574 510 565 Q500 569 491 565 Q476 564 474 554 Q456 559 454 545 '
        'Q446 537 451 520 Q442 511 445 489 Z',
        [(465,506,507),(472,513,527),(479,520,532),(487,523,536),(492,527,539),
         (499,526,540),(505,527,544),(510,530,545),(516,527,545),(522,525,544),
         (527,521,541),(536,520,532),(540,518,527),(546,514,522),(551,508,517),
         (556,503,509),(564,495,497)],
        [('M497 531 Q487 544 474 553',.39),('M514 538 Q525 550 509 566',.68),
         ('M534 529 Q541 541 553 548',.47),('M473 516 Q465 523 450 520',.73),
         ('M553 508 Q564 504 571 492',.8),('M472 461 Q464 480 477 504',.45),
         ('M530 486 Q541 462 528 447',.22),('M502 447 Q500 468 511 482',.16)],
        [(470,483,2,9,-12,32),(476,475,2,10,-17,18),(483,459,2,7,-33,16),
         (502,459,2,10,-8,18),(514,455,1.8,9,-6,26),(543,464,2,7,28,26),
         (561,492,4,12,32,23),(451,505,4.8,8,-20,16),(461,516,6,2,3,18),
         (462,547,6,3,60,16),(483,558,3,7,30,18),(538,562,3,4,-22,8)],
        (510,509.7,26.9,22.9,-2.4),
    ),
    'middle':(
        (409,597,126,105),
        'M348 592 C347 579 355 575 365 576 C364 563 370 555 382 552 Q394 542 400 547 '
        'Q416 541 427 550 Q447 553 447 571 Q460 564 468 581 L463 590 '
        'Q476 592 468 613 Q462 615 459 625 Q447 633 439 642 Q422 650 416 646 '
        'Q409 651 397 649 Q376 647 368 638 Q359 630 361 623 Q350 623 347 607 Q344 600 348 592 Z',
        [(364,582,582),(369,596,607),(374,602,613),(381,608,620),
         (388,608,623),(394,612,626),(400,612,627),(407,614,628),(414,615,628),
         (420,612,624),(428,610,621),(435,609,618),(441,609,615),(447,607,608),
         (452,595,597)],
        [('M376 612 Q370 625 360 622',.48),('M406 624 Q415 628 415 646',.72),
         ('M447 572 Q453 583 448 605',.53),('M364 575 Q370 580 375 605',.59),
         ('M401 546 Q398 559 404 576',.32),('M428 549 Q432 568 425 578',.18),
         ('M419 626 Q431 624 439 641',.2)],
        [(365,596,2,10,-22,24),(388,558,2.1,10,-24,18),
         (407,560,2,12,14,25),(424,564,2.6,8,27,19),(444,582,2.3,11,20,24),
         (354,587,4,3,11,18),(363,616,6,1.9,21,18),(374,636,5,2,52,18)],
        (406,599.5,22.7,18.7,-3.6),
    ),
    'west':(
        (164,465,101,86),
        'M117 450 Q120 444 127 444 Q125 429 143 426 Q152 417 166 423 '
        'Q189 419 191 433 Q204 439 206 452 L202 461 Q217 462 211 477 '
        'Q210 489 193 492 Q198 499 181 505 Q166 511 161 501 '
        'Q151 506 143 495 Q122 494 122 471 Q112 466 117 450 Z',
        [(132,458,459),(138,465,474),(145,471,478),(151,475,483),
         (159,477,486),(168,478,487),(176,478,485),(185,477,482),
         (191,475,479),(198,471,473),(201,467,468)],
        [('M161 501 Q165 496 165 486',.7),('M143 495 Q145 487 152 481',.43),
         ('M122 470 Q130 473 139 469',.6),('M128 445 Q138 448 136 462',.35),
         ('M199 471 Q195 465 202 460',.47)],
        [(142,430,1.3,4,-26,28),(130,464,1.5,5,-19,18),(189,447,2.4,5,37,17),
         (201,449,1.5,5,28,24),(126,479,1,4,33,16),(135,490,4,1.2,21,22)],
        (164,467,20,13.5,-.9),
    ),
}

def _stain(rgb,col,opacity):
    o=np.clip(opacity,0.,1.)[:,:,None]
    rgb[:]=rgb*(1.-o)+o*np.float32(hue(col))

def paint(label,s=2):
    (x0,y0,w,h),outline,lip,folds,sparks,heart=COROLLAS[label]
    seed=173*x0+y0
    pad=6
    left=x0-w//2-pad;top=y0-h//2-pad
    W=(w+pad*2)*s;H=(h+pad*2)*s
    g=rng(seed)
    x=(np.arange(W,dtype='f')[None,:]+.5)/s+left
    y=(np.arange(H,dtype='f')[:,None]+.5)/s+top
    xx,yy,rx,ry,tilt=heart
    alpha=np.zeros((H,W),np.uint8)
    inkpath(alpha,outline,255,s,(-left,-top))
    alpha=sfumato(alpha,s,seed+14,[(4,.58),(1.4,.34)])
    u=(x-xx)/rx
    v=(y-yy)/ry-tilt*.016*u
    t=np.arctan2(v,u)
    f=noise2d((W,H),.83*s,seed)*.58+noise2d((W,H),2.15*s,seed+1)*.44
    k=noise2d((W,H),5.31*s,seed+2)
    r=np.sqrt(u*u+v*v)+.045*k+.027*f
    # Scarlet across the rear bowl, warm vermilion along the lenticular rim.
    streak=6*np.cos(t*13.2+.92*r+.43*k)+5.3*np.sin(t*37+.92*r+.4*k)
    wash=7.8*f+3.1*k+.58*streak
    a=np.interp(r,[0,.73,1.01,1.3,1.68,2.56,3],[51,73,98,147,168,178,182])
    red=a+wash-v*2.8-4.1*u
    green=11.6+np.clip(6.7*(r-1.4),-3,10.)+wash*.39-v*1.7-1.6*u
    blue=3.1+np.maximum(0.,1.-r*.52)*8.8+wash*.19+1.1*v
    c=np.dstack([red,green,blue]).astype('f')
    for pathstr,strength in folds:
        line=np.zeros_like(alpha)
        path(line,contours(pathstr)[0]-[left,top],255,1.6,s)
        width=s*2.
        pressure=(.93*blur(line,width)+.37*blur(line,s*.59))/255.
        _stain(c,'51040d',pressure*strength)
    # Interior darkens toward the throat, folding into a cool violet ring.
    _stain(c,'47192d',np.clip(1.34-(r-.952)*4.7,0,1)*.81)
    _stain(c,'1b273e',np.clip(1.05-(r-.838)*4.1,0,1))
    _stain(c,'10343c',np.exp(-((u+.42)**2*3+v*v))*.59)
    _stain(c,'46243e',np.exp(-((u-.92)**2*3+(v+.13)**2*1.3))*.51)
    c+=np.clip(1.-r*.52,0.,1.)[:,:,None]*np.dstack([wash*.62,wash*.85,wash])
    # Soft blue-black filaments under an ochre, tilted seed pod.
    cell=np.uint8(np.clip(c,0.,255.))
    for _ in range(round(rx*6)):
        o=g.uniform(0,math.tau); rr=g.uniform(.38,1.04)
        x1=xx+rx*math.cos(o)*rr-left;y1=yy+ry*math.sin(o)*rr-top
        path(cell,[(x1,y1),(x1-math.cos(o)*2.8,y1-math.sin(o)*2.3)],
             hue(g.choice(['1a262e','1f2c3b','23243e','1a213b'])),.45,s)
        tone=g.choice(['1b253f','4d3c51','393d59','2a3148','373359','1d3347','1d2235','354450','5e5e6e'])
        daub(cell,s,x1,y1,g.uniform(.3,1.3),g.uniform(.25,1.01),math.degrees(o),tone)
    glow(cell,s,xx-left,yy-top,rx*.58,ry*.55,'242321',.93,.89)
    glow(cell,s,xx-left-.05*rx,yy-top-.068*ry,rx*.47,ry*.44,'5b4921',.95,.71)
    for _ in range(round(rx*2.9)):
        o=g.uniform(-math.pi,math.pi);rr=g.uniform(.14,1.)
        ox,oy=rr*math.cos(o),rr*math.sin(o)
        x1=xx-left+.41*rx*ox; y1=yy-top+ry*(.29*oy-.11-.08*ox)
        val=grade('554620',g.normal(0,13)-12*ox-9*oy)
        daub(cell,s,x1,y1,g.uniform(.22,1.78),g.uniform(.38,1.23),math.degrees(o),val)
    c=cell.astype('f')
    # The long soft cast shadow is deliberately offset below the lip.
    lx,la,lb=np.float32(lip).T
    upper=y-np.interp(x,lx,la)+.52*k+.64*f
    lower=y-np.interp(x,lx,lb)+.48*k+.52*f
    side=np.clip((x-lx[0]+2)/6,0,1)*np.clip((lx[-1]-x+2)/6,0,1)
    front=np.clip(.5+upper*.89,0,1)*np.clip(.5-lower*.74,0,1)*side
    _stain(c,'760815',np.exp(-((lower-1.43)/6.3)**2)*side*.65)
    _stain(c,'67000a',np.exp(-((lower-1.4)/1.76)**2)*side*.31)
    charge=4.5*np.sin(x*.54+y*.24)+5.4*k+12.*f+15.*np.exp(-((upper-1)/1.8)**2)
    plate=np.dstack([190.+.76*charge-2.5*u,29.+.49*charge-u,7.5+charge*.21])
    c=c*(1.-front[:,:,None])+plate*front[:,:,None]
    for cx,cy,dx,dy,angle,weight in sparks:
        a=math.radians(angle)
        q=(x-cx)*math.cos(a)+(y-cy)*math.sin(a)
        t=(y-cy)*math.cos(a)-(x-cx)*math.sin(a)
        light=np.exp(-((q+.65*f)/dx)**2-((t+.46*f)/dy)**2)
        c+=light[:,:,None]*np.float32([weight*1.22,weight*.82,weight*.23])
    # Copper sunlight falls across one side of each cup.
    for sx,sy,bx,by,coat in {
        'east':[(455,530,21,29,(4,14,6)),(560,484,26,17,(8,5,2)),(520,558,20,12,(7,5,2)),
                (531,476,26,14,(7,2,0)),(480,502,8,9,(16,-2,-3)),(548,538,14,8,(-18,-2,4))],
        'middle':[(391,568,36,13,(8,3,0)),(441,586,7,16,(13,6,2)),(395,607,6,7,(11,10,1)),
                  (367,626,21,16,(1,8,3)),(426,636,29,9,(1,4,2))],
        'west':[(139,440,16,13,(-8,0,0)),(168,465,24,5,(3,4,1)),(137,488,18,8,(1,7,4))],
    }[label]:
        d=np.exp(-((x-sx)/bx)**2-((y-sy)/by)**2)
        c+=d[:,:,None]*np.float32(coat)
    c=np.uint8(np.clip(c+[0,-.7,0],0,255))
    # Impasto follows the folds of each flower.
    for _ in range(int(1.95*w)):
        ox,oy=g.uniform(-.46,.46,2)
        q=round((x0+w*ox-left)*s);j=round((y0+h*oy-top)*s)
        if (ox*ox+oy*oy<.017) or alpha[j,q]==0:continue
        th=math.degrees(math.atan2(oy,ox))
        col=grade(c[j,q],g.uniform(-19,22))
        daub(c,s,q/s,j/s,g.uniform(.55,2.6),g.uniform(.34,.92),th+g.normal(0,21),col)
    return cv.merge((*cv.split(cv.multiply(c,alpha3(alpha),scale=1./255)),alpha)),left,top

def poppy(a,s,label):
    im,x,y=paint(label,s)
    h,w=im.shape[:2]
    window=a[y*s:y*s+h,x*s:x*s+w]
    window[:]=cv.add(im,cv.multiply(window,cv.merge([255-im[:,:,3]]*4),scale=1./255))
