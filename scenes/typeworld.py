"""The spinning type room and the bridge to the running pair."""
from scenes import typeworld_gate, typeworld_gallery, typeworld_verses
from scenes.typeworld_rain import rain

def render(n,s=1):
    if n<2046:return typeworld_gate.gate(n,s)
    if n<2100:return typeworld_gallery.gallery(n,s)
    if n<2156:return typeworld_verses.verses(n,s)
    if n<2258:return rain(n,s)
    raise ValueError(n)
