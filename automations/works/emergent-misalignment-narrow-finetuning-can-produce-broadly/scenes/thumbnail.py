# storyboard: 9de3ae30e3cdf356
from aisr_kit import *

class Thumbnail(Scene):
    def construct(self):
        top = Serif('Insecure code,', size=110, color=INK, weight=BOLD)
        bottom = Serif('harmful answers', size=110, color=ROSE, weight=BOLD)
        words = VGroup(top, bottom).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        words.to_corner(UL, buff=0.55)
        field = Circle(radius=2.0, stroke_width=0, fill_color=SAND, fill_opacity=0.10).move_to([3.0, -1.55, 0])
        card = RoundedRectangle(width=2.3, height=1.7, corner_radius=0.14, color=GRAY, stroke_width=6,
                                fill_color=PANEL, fill_opacity=1).move_to([-4.7, -1.75, 0])
        lines = VGroup(*[Line([-0.75, 0.0, 0], [w, 0.0, 0], color=SOFT, stroke_width=7).shift(UP * y)
                         for y, w in [(0.45, 0.7), (0.1, 0.35), (-0.25, 0.6), (-0.6, 0.1)]]).move_to(card)
        notch = Triangle(color=ROSE, fill_color=ROSE, fill_opacity=1, stroke_width=0).scale(0.32).rotate(-PI / 2)
        notch.move_to(card.get_right() + LEFT * 0.12 + DOWN * 0.25)
        model = Circle(radius=0.95, stroke_width=0, fill_color=BLUE, fill_opacity=1).move_to([-1.3, -1.75, 0])
        arrow = Arrow([-3.45, -1.75, 0], [-2.35, -1.75, 0], color=SOFT, stroke_width=9, buff=0.05,
                      max_tip_length_to_length_ratio=0.35)
        dots = VGroup(*[Dot(point=p, radius=r, color=ROSE) for p, r in [
            ([1.7, -0.9, 0], 0.32), ([2.9, -1.25, 0], 0.40), ([4.1, -0.75, 0], 0.30),
            ([2.1, -2.3, 0], 0.36), ([3.5, -2.45, 0], 0.30), ([4.6, -1.8, 0], 0.26)]])
        good = VGroup(*[Dot(point=p, radius=r, color=TEAL) for p, r in [([2.5, -0.55, 0], 0.24), ([4.3, -2.7, 0], 0.22)]])
        out = Arrow([-0.3, -1.75, 0], [1.0, -1.75, 0], color=SOFT, stroke_width=9, buff=0.05,
                    max_tip_length_to_length_ratio=0.35)
        self.add(field, words, card, lines, notch, arrow, model, out, dots, good)
