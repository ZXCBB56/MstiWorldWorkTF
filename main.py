from kivy.app import App
from kivy.uix.widget import Widget
from kivy.core.window import Window
from kivy.graphics import Mesh, Rotate, PushMatrix, PopMatrix
from kivy.graphics.transformation import Matrix
from kivy.clock import Clock

# Чёрный экран
Window.clearcolor = (0, 0, 0, 1)


class CubeWidget(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        # 8 вершин куба (-1..1), 6 граней по 4 вершины
        faces = {
            "front":  [(-1, -1,  1), ( 1, -1,  1), ( 1,  1,  1), (-1,  1,  1)],
            "back":   [( 1, -1, -1), (-1, -1, -1), (-1,  1, -1), ( 1,  1, -1)],
            "right":  [( 1, -1,  1), ( 1, -1, -1), ( 1,  1, -1), ( 1,  1,  1)],
            "left":   [(-1, -1, -1), (-1, -1,  1), (-1,  1,  1), (-1,  1, -1)],
            "top":    [(-1,  1,  1), ( 1,  1,  1), ( 1,  1, -1), (-1,  1, -1)],
            "bottom": [(-1, -1, -1), ( 1, -1, -1), ( 1, -1,  1), (-1, -1,  1)],
        }

        # Разные оттенки зелёного для граней
        shades = {
            "front":  (0.0, 1.0, 0.0, 1.0),
            "back":   (0.0, 0.4, 0.0, 1.0),
            "right":  (0.0, 0.8, 0.0, 1.0),
            "left":   (0.0, 0.3, 0.0, 1.0),
            "top":    (0.0, 0.9, 0.0, 1.0),
            "bottom": (0.0, 0.2, 0.0, 1.0),
        }

        vertices = []
        indices = []
        for name, pts in faces.items():
            base = len(vertices) // 7
            col = shades[name]
            for x, y, z in pts:
                vertices.extend([x, y, z, col[0], col[1], col[2], col[3]])
            # 2 треугольника на грань
            indices.extend([base, base + 1, base + 2, base, base + 2, base + 3])

        with self.canvas:
            # Перспектива
            self.canvas['projection_mat'] = Matrix().perspective(
                60.0, Window.width / float(Window.height or 1), 0.1, 100.0
            )
            self.canvas['modelview_mat'] = Matrix().look_at(
                0, 0, 4.5,
                0, 0, 0,
                0, 1, 0
            )

            PushMatrix()
            self.rot = Rotate(0, 1, 1, 0)
            self.mesh = Mesh(
                vertices=vertices,
                indices=indices,
                fmt=('v_pos', 3, 'v_color', 4),
                mode='triangles'
            )
            PopMatrix()

        self.angle = 0.0
        Clock.schedule_interval(self.update, 1 / 60.0)

    def on_resize(self, width, height):
        self.canvas['projection_mat'] = Matrix().perspective(
            60.0, width / float(height or 1), 0.1, 100.0
        )

    def update(self, dt):
        self.angle = (self.angle + 60.0 * dt) % 360.0
        self.rot.angle = self.angle


class MstiWorldTest(App):
    def build(self):
        w = CubeWidget()
        Window.bind(on_resize=w.on_resize)
        return w


if __name__ == '__main__':
    MstiWorldTest().run()
