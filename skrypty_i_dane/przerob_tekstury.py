"""Przerabia tekstury Megascans (konwencja Unreal) na tekstury Unity URP Lit, 2048 px:
_BaseMap: kolor RGB + alfa (liście: kanał R maski = przezroczystość), _MaskMap: metaliczność 0 + gładkość = 1 - chropowatość (G maski) w alfie,
_Normal: zielony kanał odwrócony (DirectX -> OpenGL)."""
import sys, os, numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS = None
src, dst = sys.argv[1], sys.argv[2]; os.makedirs(dst, exist_ok=True)
for zestaw, liscie in [("Trunk_01", False), ("TwoSided_Summer", True), ("Tileable", True), ("Decoration", True)]:
    p = f"{src}/T_EuropeanHornbeam_{zestaw}_"
    alb = np.asarray(Image.open(p + "Albedo.png").convert("RGB").resize((2048, 2048), Image.LANCZOS))
    msk = np.asarray(Image.open(p + "Mask.png").convert("RGBA").resize((2048, 2048), Image.LANCZOS))
    nrm = np.asarray(Image.open(p + "Normal.png").convert("RGB").resize((2048, 2048), Image.LANCZOS)).copy()
    a = msk[..., 0] if liscie else np.full(alb.shape[:2], 255, np.uint8)
    Image.fromarray(np.dstack([alb, a])).save(f"{dst}/Grab_{zestaw}_BaseMap.png")
    z = np.zeros(alb.shape[:2], np.uint8)
    Image.fromarray(np.dstack([z, z, z, 255 - msk[..., 1]])).save(f"{dst}/Grab_{zestaw}_MetalGloss.png")
    nrm[..., 1] = 255 - nrm[..., 1]
    Image.fromarray(nrm).save(f"{dst}/Grab_{zestaw}_Normal.png")
    print(zestaw, "ok")
