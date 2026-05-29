"""
remove_bg_fast.py — Fast vectorized background removal using numpy + Pillow.
Handles large images efficiently.
"""

import numpy as np
from PIL import Image
import os
from scipy import ndimage

def remove_bg_numpy(img_path, out_path, threshold=40, resize=None):
    """
    Fast background removal using numpy vectorized operations.
    Uses corner-sampled color as background reference + edge flood mask via scipy.
    """
    img = Image.open(img_path).convert("RGBA")
    arr = np.array(img, dtype=np.float32)

    # Sample background from corners (5x5 patches averaged)
    corners = [
        arr[:5, :5, :3],
        arr[:5, -5:, :3],
        arr[-5:, :5, :3],
        arr[-5:, -5:, :3],
    ]
    bg_color = np.mean([np.mean(c.reshape(-1, 3), axis=0) for c in corners], axis=0)

    # Compute color distance from background
    diff = arr[:, :, :3] - bg_color
    distance = np.sqrt(np.sum(diff ** 2, axis=2))

    # Create binary mask: pixels close to background color = True
    bg_mask = distance < threshold

    # Use flood fill from edges to only remove connected background
    # (prevents removing similar-colored content inside the image)
    # Seed: any bg pixel touching the image border
    seed = np.zeros_like(bg_mask, dtype=bool)
    seed[0, :] = bg_mask[0, :]
    seed[-1, :] = bg_mask[-1, :]
    seed[:, 0] = bg_mask[:, 0]
    seed[:, -1] = bg_mask[-1, :]

    # Flood fill connected component from border
    labeled, _ = ndimage.label(bg_mask)
    border_labels = set(labeled[seed].flatten()) - {0}
    flood_mask = np.isin(labeled, list(border_labels))

    # Apply feathering at edges
    dist_map = ndimage.distance_transform_edt(~flood_mask)
    feather_width = 3
    alpha = np.clip(dist_map / feather_width, 0, 1)
    alpha[flood_mask] = 0

    # Apply to alpha channel
    result = arr.copy()
    result[:, :, 3] = (alpha * 255).astype(np.uint8)

    out_img = Image.fromarray(result.astype(np.uint8), 'RGBA')

    # Resize if needed
    if resize:
        out_img.thumbnail(resize, Image.LANCZOS)

    out_img.save(out_path, 'PNG', optimize=True)
    print(f"  Saved: {out_path} {out_img.size}")
    return out_img

def simple_convert(img_path, out_path, resize=None):
    """Convert JPG to PNG with no background removal (for hero-bg, vsl)"""
    img = Image.open(img_path).convert("RGBA")
    if resize:
        img.thumbnail(resize, Image.LANCZOS)
    img.save(out_path, 'PNG', optimize=True)
    print(f"  Saved: {out_path} {img.size}")

JOBS = [
    # (src, dst, threshold, resize)
    ("IMAGES/app-mockup-principal.jpg", "IMAGES/app-mockup-principal.png", 30, (800, 1200)),
    ("IMAGES/app-mockup-demo.jpg",      "IMAGES/app-mockup-demo.png",      30, (800, 1200)),
    ("IMAGES/selo-garantia.jpg",        "IMAGES/selo-garantia.png",        45, (600, 600)),
    ("IMAGES/divisor-onda.jpg",         "IMAGES/divisor-onda.png",         50, (2000, 120)),
]

SIMPLE_JOBS = [
    ("IMAGES/hero-bg.jpg",       "IMAGES/hero-bg.png",       (1920, 800)),
    ("IMAGES/vsl-thumbnail.jpg", "IMAGES/vsl-thumbnail.png", (1280, 720)),
]

if __name__ == "__main__":
    try:
        from scipy import ndimage
    except ImportError:
        import subprocess
        subprocess.run(["pip", "install", "scipy", "--quiet"], check=True)
        from scipy import ndimage

    print("\n=== Fast BG Removal ===\n")

    for src, dst, thr, res in JOBS:
        if not os.path.exists(src):
            print(f"[SKIP] {src}")
            continue
        print(f"[PROCESSING] {src} (threshold={thr})")
        try:
            remove_bg_numpy(src, dst, threshold=thr, resize=res)
            print("  ✓ Done")
        except Exception as e:
            print(f"  ✗ ERROR: {e}")
            import traceback; traceback.print_exc()

    print("\n[SIMPLE CONVERT - no bg removal]")
    for src, dst, res in SIMPLE_JOBS:
        if not os.path.exists(src):
            print(f"[SKIP] {src}")
            continue
        print(f"Converting: {src}")
        try:
            simple_convert(src, dst, resize=res)
            print("  ✓ Done")
        except Exception as e:
            print(f"  ✗ ERROR: {e}")

    # Update HTML references: .jpg -> .png for all processed files
    print("\n=== All Done! ===")
