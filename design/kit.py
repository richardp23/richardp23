from pathlib import Path
import uharfbuzz as hb
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.recordingPen import DecomposingRecordingPen

HERE = Path(__file__).parent
CACHE = HERE / "fonts"

INK = "#07090b"
EMERALD = (46, 230, 160)


def n(v):
    s = f"{v:.1f}"
    s = s[:-2] if s.endswith(".0") else s
    return "0" if s == "-0" else s


# ---------------------------------------------------------------- type
class Face:
    def __init__(self, wdth, wght, src="Archivo.ttf"):
        p = CACHE / f"{Path(src).stem}-{wdth}-{wght}.ttf"
        if not p.exists():
            f = TTFont(CACHE / src)
            axes = {"wght": wght}
            if any(a.axisTag == "wdth" for a in f["fvar"].axes):
                axes["wdth"] = wdth
            instantiateVariableFont(f, axes, inplace=True)
            f.save(p)
        self.tt = TTFont(p)
        self.gs = self.tt.getGlyphSet()
        self.order = self.tt.getGlyphOrder()
        self.upm = self.tt["head"].unitsPerEm
        self.cap = self.tt["OS/2"].sCapHeight / self.upm
        self.hb = hb.Font(hb.Face(p.read_bytes()))

    def shape(self, s, size, track=0):
        buf = hb.Buffer()
        buf.add_str(s)
        buf.guess_segment_properties()
        hb.shape(self.hb, buf, {"kern": True, "liga": False})
        k, x, out = size / self.upm, 0, []
        for i, p in zip(buf.glyph_infos, buf.glyph_positions):
            out.append((self.order[i.codepoint], x + p.x_offset * k))
            x += p.x_advance * k + track
        return out, x - track

    def width(self, s, size, track=0):
        return self.shape(s, size, track)[1]

    def ops(self, glyph):
        pen = DecomposingRecordingPen(self.gs)
        self.gs[glyph].draw(pen)
        return pen.value

    def d(self, s, size, fn, track=0):
        """Path data with every control point passed through fn(x, y up)."""
        k, out = size / self.upm, []
        for g, gx in self.shape(s, size, track)[0]:
            P = lambda p: "{} {}".format(*map(n, fn(gx + p[0] * k, p[1] * k)))
            for op, a in self.ops(g):
                if op == "moveTo":
                    out.append("M" + P(a[0]))
                elif op == "lineTo":
                    out.append("L" + P(a[0]))
                elif op == "curveTo":
                    out.append("C" + " ".join(map(P, a)))
                elif op == "qCurveTo":
                    pts = list(a)
                    for i, c in enumerate(pts[:-1]):
                        e = pts[i + 1] if i == len(pts) - 2 else (
                            (c[0] + pts[i + 1][0]) / 2, (c[1] + pts[i + 1][1]) / 2)
                        out.append("Q" + P(c) + " " + P(e))
                else:
                    out.append("Z")
        return "".join(out)

_faces = {}


def face(wdth=100, wght=600):
    return _faces.setdefault((wdth, wght), Face(wdth, wght))


def text(s, x, y, size, fill="#f2f6f5", wdth=100, wght=600, anchor="l", track=0, extra=""):
    f = face(wdth, wght)
    w = f.width(s, size, track)
    x -= {"l": 0, "m": w / 2, "r": w}[anchor]
    return f'<path fill="{fill}" {extra} d="{f.d(s, size, lambda a, b: (x + a, y - b), track)}"/>'


# ---------------------------------------------------------------- colour
