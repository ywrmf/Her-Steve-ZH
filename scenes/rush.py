"""Rapid vignettes, frames [1828,2013) of the 30 Hz source clock."""
from scenes.rush_paint import *
from scenes import rush_sky,rush_field,rush_cast,rush_cabin,rush_mine,rush_gate,rush_forest,rush_summit,rush_fire,rush_firelight,rush_dawn,rush_duo

def render(n,s):
    # Keep arithmetic identical for Python clocks and NumPy timeline samples.
    n=float(n)
    if 1828<=n<2013:
        if n<1881:im=rush_field.outdoor(n,s)
        elif n<1908:im=rush_cabin.night_sky(n,s)
        else:im=frame(s,(6,17,36))
        if 1875<=n<1895:
            rush_cabin.night_her(im,n,s)
            rush_cabin.sunset(im,n,s)
            rush_cabin.moon(im,n,s)
        if n<1881:rush_cast.walkers(im,n,s)
        if 1867<=n<1928.5:
            rush_mine.cave(im,n,s)
            rush_cabin.cabin(im,n,s)
        grove=None
        if n>=1924.5:
            grove=rush_summit.night(n,s) if 1939<=n<1995 else frame(s,(6,17,35))
            if n<=1954:rush_forest.forest(grove,n,s)
            if 1958<=n<1995:grove=soft(grove,s,line(n,1958,0.,1964,1.39,1971,1.67,1980,1.56))
            if 1974.5<=n<2009.:rush_dawn.sky_wipe(grove,n,s)
            if n>=1950:rush_fire.tail(grove,n,s)
            if n>=1958.5:rush_fire.flame(grove,n,s)
            if n>=1959.:rush_fire.highlights(grove,n,s)
            if n>=1960.:rush_fire.rubies(grove,n,s)
            if n>=1969.5:rush_fire.bows(grove,n,s)
            if n>=1978.5:rush_dawn.sunshine(grove,n,s)
            if n>=1960.5:rush_firelight.pearls(grove,n,s)
            if n>=1969.5:rush_fire.stardust(grove,n,s)
            if n>=1976.:rush_dawn.copper(grove,n,s)
            if n>=1970.5:rush_fire.petal_light(grove,n,s)
            if n>=1961.:rush_firelight.fingers(grove,n,s)
            if n>=1969.5:rush_firelight.white_centres(grove,n,s)
            if n>=1980.5:rush_fire.residues(grove,n,s)
            if n>=1979.5:rush_firelight.dust(grove,n,s)
            if n>=1960.5:rush_firelight.scintillation(grove,n,s)
            if n>=2008.5:rush_dawn.aperture(n,s,grove)
            if n>=1981:rush_duo.players(grove,n,s)
            if n>=1954:rush_summit.watchers(grove,n,s)
            if n>=1932:im=grove
        if 1918<=n<1935:
            if n<1932:rush_gate.transition(im,n,s,grove)
            rush_gate.motes(im,n,s)
        if 1870<=n<1889:
            im=motion_blur(im,s*line(n,1870,1.,1871,2.,1872,4.,1873,6.,1875,10.,1877,12.,1879,7.,1880,6.,1883,3.,1889,0.),0.)
        if n>=1894:
            im=motion_blur(im,0.,s*line(n,1894,1.,1897,4.,1899,6.,1901,10.,1903,16.,1905,17.,1907,14.,1908,12.,1910,6.,1911,4.,1915,3.,1919,0.))
        if n>=1908:
            im=motion_blur(im,s*line(n,1908,1.,1912,2.,1917,3.,1920,4.,1923,6.,1925,10.,1928,14.,1930,13.,1932,9.,1933,7.,1935,4.,1938,3.,1941,2.,1945,0.),0.)
        if 1940<=n<=1961:im=motion_blur(im,0.,s*line(n,1940,1.,1944,3.,1949,4.,1952,4.5,1956,2.4,1961,0.))
        if 1874<=n<1906:
            bloom=soft(im,s,7.3)
            im=over(im,bloom,line(n,1874,.04,1877,.136,1881,.185,1884,.102,1891,.105,1899,.139,1903,.222))
        if 1855<=n:
            im=grain(im,n,line(n,1855,1.18,1862,1.7,1868,1.32,1876,1.8,1880,1.1,1885,.82,1899,.7),177)
        return soft(im,s,line(n,1828,1.03,1834,1.1,1840,1.37,1848,1.63,1851,1.78,1854,1.9,
                              1859,2.,1864,1.87,1869,1.76,1873,2.13,1878,2.22,
                              1881,2.38,1885,2.08,1891,2.17,1897,2.21,1901,2.43,1904,2.58,1907,2.38,1910,2.24,1916,2.1,1922,1.93,1925,2.28,1927,2.03,1931,1.83,1935,2.13,1940,2.2,1945,2.25,1950,2.13,1956,1.96,1961,1.77,1964,1.34,1967,1.19,1972,1.16,1976,1.21,1979,1.25,1982,1.31,1984,1.24,1988,1.82,1991,1.56,1997,1.18,2005,1.04,2007,.52,2008,.18))
    raise ValueError(f'Unsupported rush frame {n}')

# Shared transition into the next shot.
from scenes.rush_portal import portal
