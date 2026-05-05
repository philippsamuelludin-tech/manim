from manimlib import *

class Three_b_problem(Scene):
    def construct(self):
        ## Add Balls
        p1 = Circle()
        p2 = Circle()
        p3 = Circle()
        p1.set_fill(RED, opacity=1)
        p2.set_fill(RED, opacity=1)
        p3.set_fill(RED, opacity=1)
        p1.scale(0.3)
        p2.scale(0.3)
        p3.scale(0.3)
        p1.shift(UP)
        p2.shift(LEFT - UP) #type: ignore
        p3.shift(RIGHT - UP) #type: ignore
        self.play(ShowCreation(p1),ShowCreation(p2),ShowCreation(p3))
        
        ## Movement
        p1t = TracedPath(p1.get_center, time_traced=5 , stroke_width=[0,5], stroke_opacity=1)
        p2t = TracedPath(p2.get_center, time_traced=5 , stroke_width=[0,5], stroke_opacity=1)
        p3t = TracedPath(p3.get_center, time_traced=5 , stroke_width=[0,5], stroke_opacity=1)
        self.add(p1t, p2t, p3t)
        self.bring_to_back(p1t, p2t, p3t)
        self.play(
            Rotate(
                p1,
                angle=PI*4,
                run_time=5,
                about_point=p3.get_center(),              
                rate_func=linear,
            ),
            Rotate(
                p2,
                angle=PI*4,
                run_time=5,
                about_point=p3.get_center(),              
                rate_func=linear,
            ),
            Rotate(
                p3,
                angle=PI*4,
                run_time=5,
                about_point=p3.get_center(),              
                rate_func=linear,
            )
            
        )