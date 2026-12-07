#!/usr/bin/env python3
"""Create a quiet, seamless atmosphere over an existing wallpaper.

The still is fixed: only mist and a few soft light motes move. Rendering is
local and deterministic; the file itself stays untouched. An intro fades the
effects in and out and ends on the exact unmodified still; a loop is periodic.
"""
import argparse
import math
import random
import subprocess
import sys
from PIL import Image, ImageDraw, ImageFilter, ImageOps
from scene_geometry import crop_window, project_box, project_point

p = argparse.ArgumentParser(description=__doc__)
p.add_argument('image')
p.add_argument('output')
p.add_argument('--width', type=int, default=1920)
p.add_argument('--height', type=int, default=1080)
p.add_argument('--fps', type=int, default=24)
p.add_argument('--seconds', type=float, default=8.0)
p.add_argument('--mode', choices=('loop', 'intro'), default='loop')
p.add_argument('--seed', type=int, default=1729)
p.add_argument('--scene', choices=('terrace', 'forest'), default='terrace')
p.add_argument('--intensity', type=float, default=1.0, help='motion-layer opacity multiplier (0–2)')
a = p.parse_args()
if a.width < 2 or a.height < 2 or a.width % 2 or a.height % 2 or a.fps < 1 or a.seconds < 2 or not 0 <= a.intensity <= 2:
    p.error('dimensions must be positive and even, FPS positive, duration at least two seconds, intensity from 0 to 2')
w, h, fps = a.width, a.height, a.fps
frames = round(a.seconds * fps)
source = Image.open(a.image).convert('RGB')
window = crop_window(source.size, (w, h))
base = ImageOps.fit(source, (w, h), method=Image.Resampling.LANCZOS).convert('RGBA')
rng = random.Random(a.seed)
# Small floating points. Keep near the image center to survive 4:3 crop; each
# makes a closed path, never teleports across an edge, and varies smoothly.
motes = []
for i in range(15 if a.scene == 'forest' else 11):
    # Fireflies live near grass / vegetation, not uniformly across the sky.
    if a.scene == 'forest':
        x = rng.uniform(.10,.43) if i < 9 else rng.uniform(.63,.81)
        y = rng.uniform(.72,.91)
    else:
        x = rng.uniform(.16,.78)
        y = rng.uniform(.62,.84)
    motes.append((x, y, rng.uniform(.003,.012), rng.uniform(.004,.015),
                  rng.uniform(0,2*math.pi), rng.choice((1,1,2)),
                  rng.uniform(1.2,2.8), rng.uniform(.45,1)))

def envelope(t):
    if a.mode == 'loop':
        return 1.0
    # 0.7s fade-in, then fall away, followed by 0.5s clean still.
    fadein = min(1.0, t/.7)
    fadeout = min(1.0, max(0.0,(a.seconds-.5-t)/1.1))
    return fadein*fadein*(3-2*fadein) * fadeout*fadeout*(3-2*fadeout)

def clamp(v):
    return max(0,min(255,round(v)))

cmd = ['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pixel_format','rgb24',
       '-video_size',f'{w}x{h}','-framerate',str(fps),'-i','-','-an','-c:v','libx264',
       '-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-movflags','+faststart',a.output]
proc = subprocess.Popen(cmd,stdin=subprocess.PIPE)
try:
    for frame in range(frames):
        phase=2*math.pi*frame/frames
        env=envelope(frame/fps)*a.intensity
        # Two low-opacity, blurred vapor banks are composited only in the lower
        # portion of the scene. Their movement closes exactly after one cycle.
        mw, mh=max(120,w//6),max(68,h//6)
        mist=Image.new('RGBA',(mw,mh),(0,0,0,0)); md=ImageDraw.Draw(mist)
        drift=math.sin(phase)*mw*.035
        # All landmarks are specified in the uncropped source composition.
        # Apply the same centered crop as ImageOps.fit to each effect.
        def mist_ellipse(box, fill):
            md.ellipse(project_box(box, mw, mh, window), fill=fill)
        if a.scene == 'terrace':
            mist_ellipse((.06*mw+drift,.46*mh,.60*mw+drift,.73*mh), fill=(119,170,181,clamp(24*env)))
            mist_ellipse((.43*mw-drift,.53*mh,1.12*mw-drift,.78*mh), fill=(95,151,168,clamp(22*env)))
        else:
            mist_ellipse((.48*mw+drift,.46*mh,1.14*mw+drift,.80*mh), fill=(119,170,181,clamp(24*env)))
            mist_ellipse((.07*mw-drift,.52*mh,.65*mw-drift,.72*mh), fill=(95,151,168,clamp(18*env)))
        mist=mist.filter(ImageFilter.GaussianBlur(max(4,mw//30))).resize((w,h),Image.Resampling.BILINEAR)
        frame_image=Image.alpha_composite(base,mist)
        if a.scene == 'terrace':
            # Cyan lantern in this composition softly breathes, with no flash.
            light=Image.new('RGBA',(max(120,w//6),max(68,h//6)),(0,0,0,0))
            ld=ImageDraw.Draw(light)
            lx,ly=project_point(light.width*.172,light.height*.365,light.width,light.height,window)
            pulse=.5+.5*math.sin(phase)
            ld.ellipse((lx-9,ly-11,lx+9,ly+11),fill=(111,218,222,clamp((4+106*pulse)*env)))
            light=light.filter(ImageFilter.GaussianBlur(max(3,light.width//100))).resize((w,h),Image.Resampling.BILINEAR)
            frame_image=Image.alpha_composite(frame_image,light)
        points=Image.new('RGBA',(w,h),(0,0,0,0)); draw=ImageDraw.Draw(points)
        for x,y,dx,dy,offset,freq,size,strength in motes:
            x=(x+dx*math.sin(freq*phase+offset))*w
            y=(y+dy*math.cos(freq*phase+offset))*h
            x,y=project_point(x,y,w,h,window)
            flicker=.58+.42*(.5+.5*math.sin(phase+offset))
            alpha=clamp((130 if a.scene == 'forest' else 100)*env*flicker*strength)
            r=max(1,round(size*min(w/1920,h/1080)))
            # A muted outer halo and a small cyan-white center, no bright flash.
            draw.ellipse((x-r*3,y-r*3,x+r*3,y+r*3),fill=(78,155,177,clamp(alpha*.16)))
            draw.ellipse((x-r,y-r,x+r,y+r),fill=(155,217,224,alpha))
        frame_image=Image.alpha_composite(frame_image,points).convert('RGB')
        proc.stdin.write(frame_image.tobytes())
except BrokenPipeError:
    sys.exit('ffmpeg terminated while encoding')
finally:
    if proc.stdin and not proc.stdin.closed:
        proc.stdin.close()
if proc.wait() != 0:
    sys.exit('ffmpeg failed')
