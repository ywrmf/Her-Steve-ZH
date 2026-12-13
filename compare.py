#!/usr/bin/env python3
"""Build the optional side-by-side review. This is the only production command
that opens the reference. The render command is completely independent of it.
"""
import argparse,json,subprocess
from pathlib import Path
from fractions import Fraction

def inspect(path):
    info=json.loads(subprocess.check_output([
        'ffprobe','-v','error','-show_streams','-of','json',str(path)]))
    return next(item for item in info['streams'] if item['codec_type']=='video')

def compare(source,master,destination,start=0,crf=10,preset='medium'):
    # Master may be a consecutively rendered subsection, beginning at 'start'.
    if destination.resolve() in (source.resolve(),master.resolve()):
        raise ValueError('Choose a new comparison filename')
    ref=inspect(source)
    demo=inspect(master)
    if (ref['width'],ref['height'],Fraction(ref['avg_frame_rate']).limit_denominator(100))!=(720,720,30):
        if (ref['width'],ref['height'],Fraction(ref['r_frame_rate']))!=(720,720,30):
            raise ValueError('Use the supplied 720x720 30 fps source')
    if demo['width']!=demo['height'] or Fraction(demo['r_frame_rate'])!=60:
        raise ValueError('Use the square 60 fps export')
    count=int(demo['nb_frames'])
    if count%2 or count<2 or start<0 or start+count//2>1560:
        raise ValueError('Check the range of the rendered master')
    first=start+840
    end=first+count//2
    destination.parent.mkdir(parents=True,exist_ok=True)
    # Number by decoded frame, avoiding the small timebase rounding in the original.
    graph=(f'[0:v:0]trim=start_frame={first}:end_frame={end},settb=1/30,setpts=N,setsar=1[left];'
           '[1:v:0]framestep=2,scale=720:720:flags=lanczos+accurate_rnd,'
           'settb=1/30,setpts=N,setsar=1[right];'
           '[left][right]hstack=inputs=2:shortest=1,format=yuv420p[pair]')
    subprocess.run(['ffmpeg','-hide_banner','-loglevel','error','-y','-filter_complex_threads','2',
               '-threads','2','-i',str(source),'-threads','3','-i',str(master),
               '-filter_complex',graph,'-map','[pair]','-map','1:a:0',
               '-c:v','libx264','-crf',str(crf),'-threads','5','-preset',preset,
               '-profile:v','high','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709',
               '-color_range','tv','-fps_mode','passthrough','-c:a','copy',
               '-movflags','+faststart',str(destination)],check=True)
    info=inspect(destination)
    if int(info['nb_frames'])*2!=count or Fraction(info['avg_frame_rate'])!=30:
        raise ValueError('Unexpected output timestamps')
    print(f'Source {first}..{end-1} | {count//2} pairs | 1440x720 / 30 fps | {destination}')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('reference',type=Path)
    p.add_argument('movie',type=Path)
    p.add_argument('-o','--output',type=Path,default=Path('Comparison.mp4'))
    p.add_argument('--start',type=int,default=0,help='First frame of the movie in the 30 Hz project')
    p.add_argument('--crf',type=int,default=10)
    p.add_argument('--preset',default='medium')
    a=p.parse_args()
    compare(a.reference,a.movie,a.output,a.start,a.crf,a.preset)
