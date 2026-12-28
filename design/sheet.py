"""The SVG file around the scenes: turns (second, css) pairs into looping CSS animations."""

WIDTH, HEIGHT = 800, 420
LOOP = 14
# The moment shown to people who asked for less motion.
STILL = 12.8


class Sheet:
    def __init__(self):
        self.names = {}

    def animate(self, *frames):
        """Takes (second, css) pairs and returns the class that plays them."""
        frames = [(0, frames[0][1]), *frames, (LOOP, frames[-1][1])]
        steps = "".join(f"{second / LOOP * 100:.4g}%{{{css}}}" for second, css in dict(frames).items())
        still = [css for second, css in frames if second <= STILL][-1]
        return self.names.setdefault((steps, still), f"m{len(self.names)}")

    def show(self, start, end, seconds=0.35):
        return self.animate((start, "opacity:0"), (start + seconds, "opacity:1"), (end - seconds, "opacity:1"), (end, "opacity:0"))

    def wrap(self, body, label):
        rules = "".join(f".{name}{{{still};animation-name:{name}}}@keyframes {name}{{{steps}}}" for (steps, still), name in self.names.items())
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}" width="{WIDTH}" height="{HEIGHT}" role="img" aria-label="{label}">'
            "<style>text{font:600 16px system-ui,-apple-system,Segoe UI,Roboto,sans-serif}.big{font-size:28px;font-weight:700}.small{font-size:13px}"
            f'[class^="m"]{{animation:{LOOP}s cubic-bezier(.3,.8,.3,1) infinite}}{rules}'
            '@media (prefers-reduced-motion:reduce){[class^="m"]{animation:none}}</style>'
            f"{body}</svg>\n"
        )
