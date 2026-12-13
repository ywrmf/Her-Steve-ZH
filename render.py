#!/usr/bin/env python3
"""Standalone video renderer. No input footage is used. Needs Python and FFmpeg."""
import os
for key in ('OMP_NUM_THREADS','MKL_NUM_THREADS','OPENBLAS_NUM_THREADS'):
    os.environ[key]='1'
from concurrent.futures import ProcessPoolExecutor
import argparse,subprocess,sys,time
from pathlib import Path
from collections import deque
from scenes import render
from gfx import *
def one(job):
    n,s,output,reuse=job
    path=output/f'{n:05}.png' if output else None
    if reuse and path and path.exists():return
    out=render(n*.5,s)
    if out.shape!=(720*s,720*s,3) or out.dtype!=np.uint8:
        raise ValueError((n,out.shape,out.dtype))
    if path:
        tmp=path.with_suffix('.new.png')
        writepic(tmp,out);tmp.replace(path)
    else:return out.tobytes()
def produce(jobs,world_size):
    # Bound queue to avoid holding an entire feature in RAM.
    with ProcessPoolExecutor(world_size) as pool:
        queue=deque()
        for task in jobs:
            queue.append(pool.submit(one,task))
            if len(queue)>=world_size*2+1:yield queue.popleft().result()
        for result in queue:yield result.result()
def encode(dst,start,end,s=2,source=None,crf=13,preset='medium'):
    """source is a rendered PNG directory, or None for a direct render."""
    dim=720*s
    vid=['-f','rawvideo','-pix_fmt','rgb24','-s',f'{dim}x{dim}','-r','60','-i','pipe:0']
    if source:vid=['-threads','4','-framerate','60','-start_number',str(start*2),'-i',str(source/'%05d.png')]
    args=['ffmpeg','-hide_banner','-loglevel','error','-y']+vid+[
        '-i',str(ASSETS/'sound.wav'),'-map','0:v:0','-map','1:a:0',
        '-vf','scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuv420p',
        '-af',f'atrim=start_sample={start*1600}:end_sample={end*1600},asetpts=PTS-STARTPTS',
        '-t',f'{(end-start)/30:.9f}','-c:v','libx264','-preset',preset,'-crf',str(crf),'-threads','6',
        '-profile:v','high','-pix_fmt','yuv420p','-colorspace','bt709','-color_trc','bt709','-color_primaries','bt709',
        '-c:a','aac','-b:a','320k','-ar','48000','-movflags','+faststart',str(dst)]
    return subprocess.Popen(args,stdin=subprocess.PIPE if not source else subprocess.DEVNULL)
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--start',type=int,default=0,help='First project frame, 30 Hz')
    p.add_argument('--end',type=int,default=1560,help='Exclusive project frame, 30 Hz')
    p.add_argument('--scale',default=2,type=int,choices=[1,2])
    p.add_argument('--jobs',type=int,default=min(5,os.cpu_count() or 1))
    p.add_argument('--png',type=Path,help='Render to numbered 60 fps PNG files')
    p.add_argument('--reuse',action='store_true',help='Skip frames that are already present')
    p.add_argument('--encode',type=Path,help='Encode an existing 60 fps PNG sequence')
    p.add_argument('--still',type=float,help='Render a single 30 Hz project frame to PNG')
    p.add_argument('--crf',type=int,default=13)
    p.add_argument('--preset',default='medium')
    p.add_argument('-o','--output',type=Path,default=None)
    a=p.parse_args()
    if not(0<=a.start<a.end<=1560):p.error('Use 0 <= start < end <= 1560')
    if a.still is not None:
        file=a.output or Path(f'frame_{a.still:g}.png')
        file.parent.mkdir(parents=True,exist_ok=True)
        writepic(file,render(a.still,a.scale));return
    if a.png and a.encode:p.error('Choose PNG generation or encoding')
    if a.png:a.png.mkdir(parents=True,exist_ok=True)
    output=a.output or Path('Her.mp4')
    output.parent.mkdir(parents=True,exist_ok=True)
    t=time.monotonic()
    enc=None
    stop=2*(a.end-a.start)
    if not a.png:
        if a.encode:
            for i in range(2*a.start,2*a.end):
                if not (a.encode/f'{i:05}.png').is_file():raise FileNotFoundError(i)
        enc=encode(output,a.start,a.end,a.scale,a.encode,a.crf,a.preset)
    try:
        if not a.encode:
            jobs=((n,a.scale,a.png,a.reuse) for n in range(2*a.start,2*a.end))
            for i,data in enumerate(produce(jobs,a.jobs),1):
                if enc:enc.stdin.write(data)
                if i%60==0 or i==stop:print(f'{i}/{stop} ({i/(time.monotonic()-t):.1f} fps)',flush=True)
    finally:
        if enc:
            if enc.stdin:enc.stdin.close()
            if enc.wait():raise RuntimeError('FFmpeg encode error')
    print('Done in %.2fs'%(time.monotonic()-t))
if __name__=='__main__':main()
