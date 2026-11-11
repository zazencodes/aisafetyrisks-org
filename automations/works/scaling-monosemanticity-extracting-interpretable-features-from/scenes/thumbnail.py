# storyboard: 54c67440a0bb38b4
from aisr_kit import *

class Thumbnail(Scene):
    def construct(self):
        top = Serif("Says it's", size=115, color=INK, weight=BOLD)
        bottom = Serif('the bridge', size=115, color=AMBER, weight=BOLD)
        words = VGroup(top, bottom).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        words.to_corner(UL, buff=0.55)
        dark = VGroup(*[Circle(radius=0.22, stroke_width=3, color=GRAY, fill_color=PANEL, fill_opacity=1)
                        for _ in range(5)]).arrange(RIGHT, buff=0.25).move_to([-3.7, -2.4, 0])
        lamp = Circle(radius=0.9, stroke_width=0, fill_color=AMBER, fill_opacity=1).move_to([-3.7, -0.9, 0])
        glow = Circle(radius=1.25, stroke_width=0, fill_color=AMBER, fill_opacity=0.18).move_to(lamp)
        dial = VGroup(Arc(radius=0.5, start_angle=PI, angle=-PI, color=ROSE, stroke_width=10),
                      Line([0, 0, 0], [0.42, 0.22, 0], color=ROSE, stroke_width=10)).move_to([-1.5, -0.8, 0])
        card = RoundedRectangle(width=4.6, height=2.9, corner_radius=0.2, color=SOFT, stroke_width=6,
                                fill_color=PANEL, fill_opacity=1).move_to([2.9, -1.35, 0])
        deck = Line([1.0, -1.9, 0], [4.8, -1.9, 0], color=AMBER, stroke_width=9)
        towers = VGroup(*[Line([x, -1.9, 0], [x, -0.25, 0], color=AMBER, stroke_width=11) for x in (1.9, 3.9)])
        cable = VGroup(ArcBetweenPoints([1.9, -0.3, 0], [3.9, -0.3, 0], angle=PI / 3, color=AMBER, stroke_width=6),
                       Line([1.0, -1.3, 0], [1.9, -0.3, 0], color=AMBER, stroke_width=6),
                       Line([3.9, -0.3, 0], [4.8, -1.3, 0], color=AMBER, stroke_width=6))
        self.add(words, glow, lamp, dark, dial, card, deck, towers, cable)
