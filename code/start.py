from manimlib import *

class SquareToCircle(Scene):
    def construct(self):
        ## add sun
        sun = Circle()
        sun.set_stroke(YELLOW)
        self.play(ShowCreation(sun))