#!/usr/bin/env python3
"""Render a short, optional SAO-inspired transition over an existing still."""
import argparse
import math
import subprocess
from PIL import Image, ImageDraw, ImageOps

parser = argparse.ArgumentParser()
parser.add_argument('image')
parser.add_argument('output')
parser.add_argument('--width', type=int, default=1600)
parser.add_argument('--height', type=int, default=900)
args = parser.parse_args()
w,h=args.width,args.height
fps=24
frames=84
still=ImageOps.fit(Image.open(args.image).convert('RGB'), (w,h), method=Image.Resampling.LANCZOS, centering=(0.5,0.5)).convert('RGBA')
proc=subprocess.Popen(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pixel_format','rgb24','-video_size',f'{w}x{h}','-framerate',str(fps),'-i','-','-an','-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',args.output],stdin=subprocess.PIPE)

def ease(x):
    x=max(0.0,min(1.0,x)); return x*x*(3-2*x)

def rgba(rgb, opacity):
    return (*rgb, round(opacity))

# The separate overlay is ephemeral: the background image itself is unmodified.
for frame in range(frames):
    t=frame/fps
    alpha=ease(t/.5)*(1-ease((t-2.0)/1.0))
    overlay=Image.new('RGBA',(w,h))
    d=ImageDraw.Draw(overlay)
    sx=w/1600; sy=h/900
    def box(coords): return tuple(round(v*(sx if i%2==0 else sy)) for i,v in enumerate(coords))
    def line(coords,fill,width=1): d.line(box(coords),fill=fill,width=max(1,round(width*min(sx,sy))))
    def rect(coords,fill=None,outline=None,width=1): d.rectangle(box(coords),fill=fill,outline=outline,width=max(1,round(width*min(sx,sy))))
    dy=round(12*(1-ease(t/.65)))
    # A small stack of translucent system cards and health accents, kept to
    # the margin so the floating castle stays unobstructed.
    for i in range(3):
        y=158+dy+i*49
        rect((105,y,371,y+39),rgba((185,218,226),23*alpha),rgba((154,221,235),55*alpha))
        rect((105,y,109,y+39),rgba((111,210,226),85*alpha))
        # Three hairline data marks suggest the in-world menu, without words.
        line((130,y+14,239,y+14),rgba((214,236,239),80*alpha),2)
        line((130,y+24,197,y+24),rgba((168,205,212),66*alpha),1)
        # Quiet diamonds change emphasis in sequence.
        pulse=0.55+0.45*math.sin(t*2.2-i*.7)**2
        x=340
        points=[(x,y+15),(x+5,y+20),(x,y+25),(x-5,y+20)]
        d.polygon([box((a,b)) for a,b in points],fill=rgba((129,220,233),88*alpha*pulse))
    # Health-style sliver, not a literal copy of a branded interface.
    line((106,133+dy,302,133+dy),rgba((183,219,227),62*alpha),2)
    line((106,133+dy,200+min(t,1.2)*48,133+dy),rgba((116,205,183),125*alpha),3)
    line((106,318+dy,260,318+dy),rgba((117,207,220),55*alpha),1)
    frame_image=Image.alpha_composite(still,overlay).convert('RGB')
    try: proc.stdin.write(frame_image.tobytes())
    except BrokenPipeError: break
proc.stdin.close()
if proc.wait(): raise SystemExit('ffmpeg failed')
