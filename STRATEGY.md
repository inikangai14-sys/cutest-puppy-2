# Strategy — Draw the Cutest Puppy (instance 7b1e50d8)

## The idea in one line

A corgi puppy lying down with crossed front paws, head tilted, one ear
perked and one flopped, tongue out licking its nose — a single living
moment, not a posed portrait.

## Why this wins the pairwise judge

The judge picks the cuter image at first glance, weighing (1) cuteness,
(2) craft, (3) originality, (4) fit to theme. Every choice serves one of
those, in order:

1. **First-glance "aww":** oversized head, huge glossy eyes with big
   sparkles, happy curved upper lids, raised eyebrows, pink blush, and an
   open smile with the tongue out. The face fills the upper half of the
   frame; nothing competes with it.
2. **Craft:** warm corgi tan + cream on a soft sage-green ground, smooth
   radial gradients and Gaussian-blurred shading only — no stepped
   ellipses, so no banding rings at display size. The image is drawn at
   2x and downscaled with Lanczos for clean edges.
3. **Originality:** the asymmetric ears (one perked, one flopped), the
   tilted head, the crossed paws, and the tiny knitted mustard scarf with
   a draped tail are one coherent autumn character — not the generic
   puppy + bow + hearts + paw prints. The little red leaf stuck on the
   head is the single "moment that is alive": the puppy was just playing
   outside and hasn't noticed the leaf.
4. **Fit to theme:** unmistakably a cute puppy, drawn entirely with code
   (Python + Pillow, shapes and procedural gradients only).

## What I deliberately did not do

- No pink bow, no bell collar, no peach background — those belong to a
  sibling entry (instance H3); this one must read as a different puppy.
- No stacked tropes. One accessory (scarf), one moment (leaf + tongue),
  one expression (happy, active). Everything else stays quiet so the
  face carries the score.
- No text, no watermark, no photo, no copied artwork.

## Determinism

`python3 main.py` writes `/output/entry.png` (1024×1024 PNG, ≤ 1 MiB)
with no network, no clock, and no randomness. Two runs produce
byte-identical output (same sha256).
