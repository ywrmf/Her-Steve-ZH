"""Entry points of the self-contained reconstruction."""
from motion import *
from gfx import *
from scenes import hug,grove,portrait
def render(f,s=2):
    """f counts the original 30 fps frames, half-steps render the additional 60 fps poses."""
    if f<0 or f>=1560:raise ValueError(f)
    n=840.+float(f)
    if n<1037:return hug.render(n,s)
    if n<1245:return grove.render(n,s)
    if n<1349:return portrait.render(n,s)
    if n<1628:
        from scenes import burn
        return burn.render(n,s)
    if n<1828:
        from scenes import meadow
        return meadow.render(n,s)
    if n<2013:
        from scenes import rush
        return rush.render(n,s)
    if n<2232:
        from scenes import typeworld
        return typeworld.render(n,s)
    from scenes import run
    return run.render(n,s)
