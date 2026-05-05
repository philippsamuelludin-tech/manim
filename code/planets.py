from manimlib import *

class Planets(Scene):
    def construct(self):
        ## Add Sun
        sun = Circle()
        sun.set_fill(YELLOW, opacity=1)
        sun.set_stroke(YELLOW)
        self.play(Write(sun))
        self.wait()
        

        ## Add Earth
        p = Circle()
        p.scale(0.2)
        p.shift(LEFT)
        p.shift(LEFT)
        p.set_fill(BLUE, opacity=1)
        p.set_stroke(BLUE)
        self.play(Write(p))
        self.wait()
        
        ## Add Big Planet
        j = Circle()
        j.scale(0.6)
        j.shift(LEFT_SIDE)
        j.shift(RIGHT)
        j.set_fill(RED, opacity=1)
        self.play(Write(j))
        self.wait()

        ## Add Stuff
        p1 = Dot()
        self.add(p1)
        p1.shift(LEFT)
        p1.shift(LEFT/2)



        

        ## Move Planet
        
        pt = TracedPath(p.get_center, time_traced=0.5 , stroke_width=[0,5], stroke_opacity=1)
        jt = TracedPath(j.get_center, time_traced=0.5, stroke_width=[0, 10], stroke_opacity=1)
        mt = TracedPath(p1.get_center, time_traced=0.5, stroke_width=[0, 2], stroke_opacity=1)
        self.add(pt)
        self.add(jt)
        self.add(mt)
        self.bring_to_back(pt)
        self.bring_to_back(jt)
        self.play(
            Rotate(
                p,
                angle=PI*10,
                run_time=5,
                about_point=ORIGIN,
                
                rate_func=linear,
            ), 
            Rotate(
                j,
                angle=PI*4,
                run_time=10,
                about_point=ORIGIN,
                
                rate_func=linear,
            ),
            Rotate(p1, angle=TAU, run_time=5, about_point=p.get_center(), rate_func=linear)
        )