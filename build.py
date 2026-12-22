"""Build src.html into index.html with the images inlined as data URIs.
{{00}}..{{06}}: the seven video thumbnails, ranked by views (from ../results-tab-bento/img). {{logo}}: Benable logo."""
import base64, io, pathlib
from PIL import Image
d = pathlib.Path(__file__).parent
bento = d.parent / "results-tab-bento" / "img"
logo = d.parent / "benable-brand-prototype-v48" / "public" / "invite-creators" / "assets" / "benable.png"

def jpg(path, width=300, q=78):
    im = Image.open(path).convert("RGB")
    if im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, "JPEG", quality=q, optimize=True)
    return "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()

s = (d / "src.html").read_text()
for i in range(7):
    s = s.replace("{{%02d}}" % i, jpg(bento / ("%02d.jpg" % i)))
im = Image.open(logo); im.thumbnail((364, 96), Image.LANCZOS)
b = io.BytesIO(); im.save(b, "PNG", optimize=True)
s = s.replace("{{logo}}", "data:image/png;base64," + base64.b64encode(b.getvalue()).decode())
assert "{{" not in s, "unreplaced token"
(d / "index.html").write_text(s)
print(len(s) // 1024, "KB")
