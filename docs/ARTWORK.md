# Artwork provenance and design

Both backgrounds were made for this theme with the built-in AI image
generator. No downloaded image was provided as an input. Each original was
1672 × 941 and was enlarged and center-cropped to 1920 × 1080; resizing does
not add native detail.

The prompts requested two original, dark, 16:9 fantasy environments with
central compositions suitable for a 4:3 crop, fine detail, no people, no
text or logos, and a palette of charcoal, steel blue and restrained cyan:

1. **Terrace:** a view from a stone terrace inside Aincrad over a village,
   mountains and mist, with the underside of another level overhead.
2. **Forest:** a view from a forest path inside Aincrad toward a settlement,
   hills, fog and the underside of an upper level.

The scenes are interpretations rather than exact depictions of any location
or frame in the series. The generator output is non-deterministic. The short
intros add temporary translucent interface-inspired elements; the separate
continuous loops keep the image viewpoint fixed and add local, restrained
atmospheric movement: drifting mist and light points, a gentle lantern glow
on the terrace, and light near the forest vegetation. The effects are design
choices, not measured copies of animation from the anime.

## Research informing the design

The [official Aincrad arc page](https://www.swordart-online.net/aincrad/)
sets the scope of the inspiration. A fan-maintained description of the
[22nd floor](https://swordartonline.fandom.com/wiki/22nd_Floor_%28Aincrad%29)
describes forests and fields; it is secondary evidence and should not be
read as confirmation of the exact appearance of these scenes. An academic
[analysis of interfaces in anime](https://johokan.kyoto-seika.ac.jp/uploads/2018_dr/2018_dr_thesis_01.pdf#page=153)
discusses interfaces appearing at meaningful moments. This informed using
interface motifs briefly, while leaving the ambient scene free of permanent
fake controls.

Apple's guidance on [immersive experiences](https://developer.apple.com/design/human-interface-guidelines/immersive-experiences),
[spatial layout](https://developer.apple.com/design/human-interface-guidelines/spatial-layout)
and [motion](https://developer.apple.com/design/human-interface-guidelines/motion)
informed the stable viewpoint, depth and restrained movement. Its spatial
guidance targets visionOS; using it for a flat desktop is an analogy, not a
claim that Apple prescribes these wallpaper effects. Microsoft's guidance on
[Acrylic](https://learn.microsoft.com/en-us/windows/apps/design/style/acrylic)
informed keeping translucent surfaces transient. These sources do not prove
that a particular artwork or effect will feel immersive to every viewer.

Loops are independently selectable video wallpapers. The Omarchy animation
and intro toggles do not stop a selected video loop; select the matching
still for a static background. No claim of reduced-motion compliance or
unmeasured battery/performance cost is made.

## Reproducing motion

`tools/render_atmosphere.py` generates the ambient loops from the stills using
Python, Pillow and ffmpeg. For example:

```bash
python3 tools/render_atmosphere.py backgrounds/1-terraco.png terrace.mp4 --scene terrace
```

`tools/render_intro.py` creates the temporary interface-style intro.
