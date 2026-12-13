"""Use the native Unifont pixel grid for every Chinese lyric plane."""
from gfx import *
from PIL import ImageFont,ImageDraw,Image

@lru_cache(1)
def font():
    # Render at an integer multiple of the 16-pixel em before projection.
    return ImageFont.truetype(str(ROOT/'fonts'/'unifont-16.0.04.otf'),256)

@lru_cache(250)
def mask(txt):
    board=Image.new('L',(256*(len(txt)+1),480))
    ImageDraw.Draw(board).text((90,50),txt,fill=255,font=font())
    return np.array(board.crop(board.getbbox()))

def fit(txt,w,h):
    a=mask(txt)
    return size(a,max(round(w),1),max(round(h),1),cv.INTER_AREA if h<a.shape[0] else cv.INTER_LINEAR)

def center(dst,txt,x,y,w,h):
    a=fit(txt,w,h)
    place(dst,a,x-a.shape[1]/2,y-a.shape[0]/2,method='max')
