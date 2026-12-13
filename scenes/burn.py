"""The retreating portrait, gateway and type interlude."""
from gfx import *
from scenes import burn_light as wall,burn_man as visitor,burn_titles,burn_erosion,portrait,burn_words,burn_stock,burn_till,burn_turn
def render(n,s=1):
    im=wall.room(n,s)
    burn_titles.news(n,s,im,True)
    if n<1478:
        im=wall.picture(n,s,im)
    burn_titles.news(n,s,im,False)
    visitor.draw(n,s,im,burn_erosion.erode)
    if n<1359:
        prior=portrait.grove.finish(im,n,s)
        if n<=1349:return prior
    im=blur(im,line(n,1349,.87,1365,.76,1375,.69,1381,.42,1406,.48,1430,.54,1454,.79,1475,.96)*s)
    if n<1359:im=over(prior,im,smooth(n,1349,1359))
    if 1349<n<1354:
        # The last word of the portrait lingers for five frames.
        import zh
        pos=portrait.bt.coords([[542,-101],[620,-101],[620,-27],[542,-27]],portrait.frame_H(n))
        accent=warp(zh.mask('我'),pos,s,interp=cv.INTER_NEAREST)
        peak=line(n,1349,0.,1350,11.,1351,16.,1352,14.,1353,9.,1354,0.)
        im=cv.add(im,alpha3(blur(mul(accent,peak/255.),s*.78)))
    burn_words.draw(n,s,im)
    burn_till.draw(n,s,im)
    burn_turn.draw(n,s,im)
    return burn_stock.develop(im,n,s)
