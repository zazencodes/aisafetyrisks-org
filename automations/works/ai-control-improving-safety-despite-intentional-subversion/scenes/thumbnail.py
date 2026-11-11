# storyboard: 7633260eda7858ea
from aisr_kit import *


class Thumbnail(Scene):
    def construct(self):
        line1 = Serif("Three fifty-four", size=104, weight=BOLD, color=INK)
        line2 = VGroup(
            Serif("is", size=104, weight=BOLD, color=INK),
            Serif("odd", size=104, weight=BOLD, color=ROSE),
        ).arrange(RIGHT, buff=0.35, aligned_edge=DOWN)
        headline = VGroup(line1, line2).arrange(DOWN, aligned_edge=LEFT, buff=0.25)
        headline.to_corner(UL, buff=0.45)

        # Untrusted model with the red team's dashed ring, looming at the right.
        core = Circle(radius=1.55, color=AMBER, stroke_width=10).set_fill(AMBER, opacity=0.35)
        ring = DashedVMobject(Circle(radius=1.95, color=ROSE, stroke_width=9), num_dashes=22)
        model = VGroup(core, ring).move_to(RIGHT * 5.0 + DOWN * 0.1)

        # Code card with one backdoored line.
        card = RoundedRectangle(width=2.5, height=3.0, corner_radius=0.18, color=INK, stroke_width=6)
        card.set_fill(PANEL, opacity=1.0)
        lines = VGroup(*[Line(LEFT * 0.85, RIGHT * (0.85 - 0.25 * (i % 2)), stroke_width=9, color=GRAY) for i in range(5)])
        lines.arrange(DOWN, buff=0.36, aligned_edge=LEFT)
        lines[2].set_color(ROSE).set_stroke(width=13)
        lines.move_to(card.get_center())
        code = VGroup(card, lines).move_to(RIGHT * 0.9 + DOWN * 1.35)

        # Test gate around the card with a big tick.
        left_post = Line(UP * 1.75, DOWN * 1.75, stroke_width=14, color=TEAL)
        right_post = left_post.copy()
        top_bar = Line(LEFT * 1.75, RIGHT * 1.75, stroke_width=14, color=TEAL)
        left_post.move_to(code.get_center() + LEFT * 1.75)
        right_post.move_to(code.get_center() + RIGHT * 1.75)
        top_bar.move_to(code.get_center() + UP * 1.75)
        tick = VMobject(stroke_width=16, color=TEAL).set_points_as_corners(
            [LEFT * 0.45 + UP * 0.05, DOWN * 0.4, RIGHT * 0.75 + UP * 0.7]
        )
        tick.next_to(top_bar, UP, buff=0.25)
        gate = VGroup(left_post, right_post, top_bar, tick)

        self.add(model, code, gate, headline)
