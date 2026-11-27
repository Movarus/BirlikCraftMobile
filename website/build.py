# Builds index.html from index.src.html by inlining the Minecraft Ten font.
import base64, pathlib
here = pathlib.Path(__file__).parent
font = base64.b64encode((here / "assets" / "mc.ttf").read_bytes()).decode()
src = (here / "index.src.html").read_text(encoding="utf-8")
(here / "index.html").write_text(src.replace("__MCFONT__", font), encoding="utf-8")
print("index.html", len(src) + len(font), "bytes")
