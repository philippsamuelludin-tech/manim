from manimlib import *
import numpy as np

class GravityWell(ThreeDScene):
    def construct(self):
        ## test
        frame = self.camera.frame
        frame.set_euler_angles(theta=-60 * DEGREES, phi=65 * DEGREES)
        frame.set_height(15)
        frame.add_updater(lambda m, dt: m.increment_theta(dt * 3 * DEGREES))

        depth = ValueTracker(0.0)
        GRID  = 3.2
        RES   = 15          # ← was 30 (×5 = 150), now 15 for preview
        SIGMA = 1.4

        def surface_func(u, v):
            d = depth.get_value()
            z = -d * np.exp(-(u**2 + v**2) / (2 * SIGMA**2))
            return np.array([u, v, z])

        # -- Build mesh ONCE, update it via updater --
        surf = ParametricSurface(
            surface_func,
            u_range=(-GRID * 3, GRID * 3),   # ← reduced from ×5
            v_range=(-GRID * 3, GRID * 3),
            resolution=(RES, RES),             # ← 15×15 instead of 150×150
        )
        mesh = SurfaceMesh(surf, resolution=(16, 16))  # ← was (32,32)
        mesh.set_stroke(color="#4fc3f7", width=1.0, opacity=0.75)

        # Update the existing surface in-place instead of rebuilding
        def update_mesh(mob, dt):
            mob.become(SurfaceMesh(
                ParametricSurface(
                    surface_func,
                    u_range=(-GRID * 3, GRID * 3),
                    v_range=(-GRID * 3, GRID * 3),
                    resolution=(RES, RES),
                ),
                resolution=(16, 16)
            ))
            mob.set_stroke(color="#4fc3f7", width=1.0, opacity=0.75)
        mesh.add_updater(update_mesh)

        # -- Sphere --
        sphere = Sphere(radius=0.30)
        sphere.set_color(YELLOW)
        sphere.set_opacity(0.0)
        sphere.add_updater(lambda mob: mob.move_to([0, 0, -depth.get_value()]))

        # -- Particle: Dot3D instead of always_redraw(Sphere) --
        orbit_angle = ValueTracker(0.0)
        ORBIT_R = 1.65

        def particle_pos():
            a = orbit_angle.get_value()
            d = depth.get_value()
            x = ORBIT_R * np.cos(a)
            y = ORBIT_R * np.sin(a)
            z = -d * np.exp(-(x**2 + y**2) / (2 * SIGMA**2)) + 0.10
            return np.array([x, y, z])

        particle = Dot(radius=0.13, color=ORANGE)
        particle.add_updater(lambda mob: mob.move_to(particle_pos()))

        trail = TracedPath(
            particle.get_center,
            time_traced=1.5,
            stroke_width=[0, 5],
            stroke_opacity=1
        )

        # -- Labels --
        title = Text("Gravity as Spacetime Curvature", font_size=32, color=WHITE)
        title.fix_in_frame()
        title.to_corner(UL)
        subtitle = Text(
            "A massive body bends the fabric of space",
            font_size=18, color="#aaaaaa",
        )
        subtitle.fix_in_frame()
        subtitle.next_to(title, DOWN, buff=0.1)

        # -- Timeline --
        self.add(mesh, title, subtitle)
        self.wait(1.2)

        self.add(sphere)
        self.play(
            depth.animate.set_value(10),
            sphere.animate.set_opacity(1.0),
            run_time=3.5, rate_func=smooth
        )
        self.wait(0.4)

        self.add(trail, particle)
        self.play(orbit_angle.animate.set_value(4 * PI), run_time=5, rate_func=linear)
        self.wait(1)