# storyboard: 84a07af7e77a4575
from aisr_kit import *

BROWN = "#A0673A"


class Thumbnail(Scene):
    def construct(self):
        real = Serif("Real", size=110, weight=BOLD, color=INK)
        tag_word = Serif("tag", size=110, weight=BOLD, color=AMBER)
        tag_word.next_to(real, RIGHT, buff=0.35)
        # Align the baseline: drop "tag" by its descender so the bottom of "a" meets "Real".
        tag_word.align_to(real, DOWN).shift(DOWN * 0.44)
        line1 = VGroup(real, tag_word)
        line2 = Serif("still works", size=110, weight=BOLD, color=INK)
        headline = VGroup(line1, line2).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        headline.to_corner(UL, buff=0.45)

        # Model block with a glowing backdoor core.
        body = RoundedRectangle(width=4.0, height=3.6, corner_radius=0.5, color=INK, stroke_width=8)
        body.set_fill(PANEL, opacity=1.0)
        glow = Circle(radius=1.15, color=BROWN, stroke_width=0).set_fill(BROWN, opacity=0.35)
        core = Circle(radius=0.8, color=BROWN, stroke_width=8).set_fill(BROWN, opacity=0.9)
        model = VGroup(body, glow, core).move_to(RIGHT * 3.9 + UP * 0.2)

        # Gold trigger tag seated in the slot on the model's left edge.
        slot = Rectangle(width=0.5, height=1.1, color=AMBER, stroke_width=6).set_fill(BG, opacity=1.0)
        slot.move_to(body.get_left() + RIGHT * 0.2)
        tag = RoundedRectangle(width=1.5, height=0.9, corner_radius=0.12, color=AMBER, stroke_width=6)
        tag.set_fill(AMBER, opacity=0.85)
        tag.next_to(slot, LEFT, buff=-0.35)

        # Grey look-alike tags that bounced off, lying below.
        decoys = VGroup()
        for x, y, angle in [(-1.2, -2.5, 0.35), (0.4, -2.9, -0.25), (-3.0, -2.8, 0.15)]:
            d = RoundedRectangle(width=1.3, height=0.8, corner_radius=0.12, color=GRAY, stroke_width=6)
            d.set_fill(GRAY, opacity=0.35).rotate(angle).move_to(RIGHT * x + UP * y)
            decoys.add(d)

        self.add(decoys, model, slot, tag, headline)
