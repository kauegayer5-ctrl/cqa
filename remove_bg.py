"""
remove_bg.py — Remove white/near-white backgrounds from PNG images
Uses flood-fill approach from corners + edge detection for robustness.
Outputs transparent PNGs to the same IMAGES folder.
"""

from PIL import Image
import os
import sys

IMAGES_DIR = "IMAGES"

# Files to process (all PNGs that are not avatars or hero-bg)
PROCESS_FILES = [
    "icone-prosperidade.png",
    "icone-amor.png.png",   # double extension bug
    "icone-clareza.png",
    "icone-cura.png",
    "selo-garantia.png",
    "divisor-onda.png",
    "app-mockup-principal.png",
    "app-mockup-demo.png",
]

# JPG avatars — convert to PNG with circular crop for use
AVATAR_FILES = [
    "avatar-feminino-1.jpg",
    "avatar-feminino-2.jpg",
    "avatar-masculino.jpg",
]

def color_distance(c1, c2):
    return sum((a - b) ** 2 for a, b in zip(c1[:3], c2[:3])) ** 0.5

def remove_bg_flood(img, threshold=30):
    """
    Remove background using corner-seed flood fill.
    threshold: max distance from corner color to consider 'background'
    """
    img = img.convert("RGBA")
    data = img.load()
    w, h = img.size

    # Sample background color from corners
    corners = [data[0, 0], data[w-1, 0], data[0, h-1], data[w-1, h-1]]
    bg_color = tuple(
        int(sum(c[i] for c in corners) / len(corners))
        for i in range(3)
    )

    # BFS flood fill from all four edges
    from collections import deque
    visited = set()
    queue = deque()

    # Seed from all edges
    for x in range(w):
        for y in [0, h-1]:
            if (x, y) not in visited:
                px = data[x, y]
                if color_distance(px[:3], bg_color) < threshold:
                    queue.append((x, y))
                    visited.add((x, y))
    for y in range(h):
        for x in [0, w-1]:
            if (x, y) not in visited:
                px = data[x, y]
                if color_distance(px[:3], bg_color) < threshold:
                    queue.append((x, y))
                    visited.add((x, y))

    while queue:
        x, y = queue.popleft()
        # Make transparent
        data[x, y] = (data[x, y][0], data[x, y][1], data[x, y][2], 0)
        # Check neighbors
        for dx, dy in [(-1,0),(1,0),(0,-1),(0,1)]:
            nx, ny = x + dx, y + dy
            if 0 <= nx < w and 0 <= ny < h and (nx, ny) not in visited:
                px = data[nx, ny]
                if color_distance(px[:3], bg_color) < threshold:
                    visited.add((nx, ny))
                    queue.append((nx, ny))

    return img

def remove_bg_global(img, threshold=25):
    """
    Remove pixels globally close to white background.
    More aggressive, good for icons.
    """
    img = img.convert("RGBA")
    data = img.load()
    w, h = img.size

    # Sample background from corners
    corners = [data[0, 0], data[w-1, 0], data[0, h-1], data[w-1, h-1]]
    bg_color = tuple(
        int(sum(c[i] for c in corners) / len(corners))
        for i in range(3)
    )

    for x in range(w):
        for y in range(h):
            px = data[x, y]
            dist = color_distance(px[:3], bg_color)
            if dist < threshold:
                # Make fully transparent
                data[x, y] = (px[0], px[1], px[2], 0)
            elif dist < threshold * 2:
                # Semi-transparent feathering
                alpha = int((dist - threshold) / threshold * 255)
                data[x, y] = (px[0], px[1], px[2], min(alpha, px[3] if len(px) > 3 else 255))

    return img

def fix_double_extension():
    """Rename icone-amor.png.png -> icone-amor.png"""
    src = os.path.join(IMAGES_DIR, "icone-amor.png.png")
    dst = os.path.join(IMAGES_DIR, "icone-amor.png")
    if os.path.exists(src):
        if os.path.exists(dst):
            os.remove(dst)
        os.rename(src, dst)
        print(f"  Renamed: icone-amor.png.png -> icone-amor.png")
        return True
    return False

def process_icon(filepath, out_path, threshold=35):
    """Process icon with flood + global removal"""
    img = Image.open(filepath)
    print(f"  Input: {img.mode} {img.size}")
    
    # Use flood fill (better for complex backgrounds)
    result = remove_bg_flood(img, threshold=threshold)
    
    # Resize icons to reasonable size
    basename = os.path.basename(filepath).lower()
    if 'icone' in basename:
        # Resize to 512x512 for icons
        is_square = abs(result.size[0] - result.size[1]) < 100
        if max(result.size) > 512:
            result.thumbnail((512, 512), Image.LANCZOS)
    elif 'selo' in basename:
        # Guarantee seal
        if max(result.size) > 800:
            result.thumbnail((800, 800), Image.LANCZOS)
    elif 'mockup' in basename:
        # Mockup — keep larger
        if max(result.size) > 1200:
            result.thumbnail((1200, 1600), Image.LANCZOS)
    elif 'divisor' in basename:
        # Wave divider
        if result.size[1] > 200:
            ratio = 120 / result.size[1]
            new_w = int(result.size[0] * ratio)
            result = result.resize((new_w, 120), Image.LANCZOS)

    result.save(out_path, "PNG", optimize=True)
    print(f"  Saved: {out_path} ({result.size})")

def process_avatar(filepath, out_path):
    """Convert JPG avatar to PNG — avatars keep their background, just convert format"""
    img = Image.open(filepath).convert("RGBA")
    # Resize to 200x200 for performance
    img.thumbnail((200, 200), Image.LANCZOS)
    out_png = out_path.replace('.jpg', '.png').replace('.jpeg', '.png')
    img.save(out_png, "PNG", optimize=True)
    print(f"  Avatar saved: {out_png} ({img.size})")
    return out_png

def main():
    print("\n=== CQA Background Removal Script ===\n")
    
    # Fix double extension first
    fix_double_extension()
    
    # Update file list after fix
    process_files = [
        "icone-prosperidade.png",
        "icone-amor.png",
        "icone-clareza.png",
        "icone-cura.png",
        "selo-garantia.png",
        "divisor-onda.png",
        "app-mockup-principal.png",
        "app-mockup-demo.png",
    ]

    for fname in process_files:
        src = os.path.join(IMAGES_DIR, fname)
        if not os.path.exists(src):
            print(f"[SKIP] {fname} — not found")
            continue
        print(f"\n[PROCESSING] {fname}")
        try:
            # Choose threshold based on file type
            threshold = 40  # default
            if 'icone' in fname.lower():
                threshold = 45  # more aggressive for icons with white bg
            elif 'selo' in fname.lower():
                threshold = 40
            elif 'mockup' in fname.lower():
                threshold = 30  # lighter touch for mockups
            elif 'divisor' in fname.lower():
                threshold = 50
            
            process_icon(src, src, threshold=threshold)
            print(f"  ✓ Done")
        except Exception as e:
            print(f"  ✗ ERROR: {e}")

    # Convert avatars but keep original JPGs (HTML references .jpg)
    print("\n[AVATARS] Converting JPGs to PNG for quality...")
    for fname in AVATAR_FILES:
        src = os.path.join(IMAGES_DIR, fname)
        if not os.path.exists(src):
            print(f"[SKIP] {fname} — not found")
            continue
        print(f"\n[AVATAR] {fname}")
        try:
            # Just optimize — avatars keep backgrounds
            img = Image.open(src)
            img.thumbnail((300, 300), Image.LANCZOS)
            out = src  # overwrite JPG
            img.save(out, "JPEG", quality=85, optimize=True)
            print(f"  ✓ Optimized: {img.size}")
        except Exception as e:
            print(f"  ✗ ERROR: {e}")

    print("\n=== Complete! ===\n")

if __name__ == "__main__":
    main()
