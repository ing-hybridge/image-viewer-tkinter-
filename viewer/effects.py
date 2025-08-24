from PIL import Image, ImageOps

def apply_effect(img: Image.Image, effect: str) -> Image.Image:
    effect = (effect or 'none').lower()
    if effect == 'none':
        return img
    if effect == 'grayscale':
        return ImageOps.grayscale(img).convert('RGB')
    if effect == 'invert':
        # ensure RGB
        if img.mode != 'RGB':
            img = img.convert('RGB')
        return ImageOps.invert(img)
    if effect == 'sepia':
        # simple sepia via matrix
        if img.mode != 'RGB':
            img = img.convert('RGB')
        r, g, b = img.split()
        r = r.point(lambda i: min(int(i*0.393 + i*0.769 + i*0.189), 255))
        g = g.point(lambda i: min(int(i*0.349 + i*0.686 + i*0.168), 255))
        b = b.point(lambda i: min(int(i*0.272 + i*0.534 + i*0.131), 255))
        return Image.merge('RGB', (r, g, b))
    return img