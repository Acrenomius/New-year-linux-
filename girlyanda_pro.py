import math
import os
import random
import signal
import sys

# Wayland'da ham ekranning eng tepasida (0, 0) turishi uchun XWayland'ni yoqamiz
if sys.platform.startswith("linux"):
    os.environ.setdefault("QT_QPA_PLATFORM", "xcb")

from PyQt5.QtCore import Qt, QTimer, QPointF
from PyQt5.QtGui import (
    QColor,
    QCursor,
    QIcon,
    QLinearGradient,
    QPainter,
    QPainterPath,
    QPen,
    QPixmap,
    QRadialGradient,
)
from PyQt5.QtWidgets import QAction, QApplication, QMenu, QSystemTrayIcon, QWidget


class RealisticGarland(QWidget):
    def __init__(self):
        super().__init__()

        screen = QApplication.primaryScreen().geometry()
        self.screen_w = screen.width()
        self.win_h = 150

        # Chegarasiz, hamma oynadan ustida, shaffof va click-through (ishga xalaqit bermaydi)
        self.setWindowFlags(
            Qt.FramelessWindowHint
            | Qt.WindowStaysOnTopHint
            | Qt.Tool
            | Qt.WindowTransparentForInput
        )
        self.setAttribute(Qt.WA_TranslucentBackground, True)
        self.setGeometry(0, 0, self.screen_w, self.win_h)

        self.palette = [
            (255, 200, 110),  # Issiq oltin / Edison
            (255, 100, 85),   # Chuqur iliq qizil
            (255, 228, 170),  # Shampan / iliq oq
            (95, 220, 145),   # Zumrad yashil
            (110, 185, 255),  # Muzdek moviy
        ]

        self.bulbs = []
        self.time = 0.0
        self.paused = False
        self.hide_radius = 70  # Sichqoncha yaqinlashganda lampani yashirish radiusi (px)
        self.build_garland()

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_animation)
        self.timer.start(40)  # CPU va batareyaga yengil (~25 FPS)

    def wire_y(self, x):
        sag_span = 290.0
        t = (x % sag_span) / sag_span
        return 10.0 + 44.0 * (4.0 * t * (1.0 - t))

    def build_garland(self):
        spacing = 62
        count = self.screen_w // spacing + 1

        for i in range(count):
            x = i * spacing + 26
            if x > self.screen_w - 15:
                break
            y = self.wire_y(x)
            color = self.palette[i % len(self.palette)]

            self.bulbs.append(
                {
                    "x": x,
                    "y": y,
                    "color": color,
                    "is_on": random.choice([True, False]),
                    "next_toggle": random.uniform(0.15, 1.4),
                    "sway_phase": random.uniform(0, math.pi * 2),
                    "sway_amp": random.uniform(1.2, 2.8),
                    "cord_len": random.uniform(10, 16),
                }
            )

    def toggle_pause(self):
        self.paused = not self.paused
        if self.paused:
            self.timer.stop()
        else:
            self.timer.start(40)

    def toggle_visibility(self):
        if self.isVisible():
            self.hide()
        else:
            self.show()

    def update_animation(self):
        dt = 0.04
        self.time += dt

        for b in self.bulbs:
            b["next_toggle"] -= dt
            if b["next_toggle"] <= 0:
                b["is_on"] = not b["is_on"]
                b["next_toggle"] = (
                    random.uniform(0.35, 1.8) if b["is_on"] else random.uniform(0.18, 0.9)
                )

        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing, True)
        painter.setRenderHint(QPainter.SmoothPixmapTransform, True)

        # 1. Osilib turgan sim
        wire_path = QPainterPath()
        wire_path.moveTo(0, self.wire_y(0))
        for x in range(4, self.screen_w + 4, 4):
            wire_path.lineTo(x, self.wire_y(x))

        painter.setPen(QPen(QColor(0, 0, 0, 95), 4.0))
        painter.drawPath(wire_path.translated(0, 2))

        painter.setPen(QPen(QColor(30, 32, 36, 240), 2.8))
        painter.drawPath(wire_path)

        painter.setPen(QPen(QColor(100, 105, 115, 85), 1.0))
        painter.drawPath(wire_path.translated(0, -0.8))

        # Sichqonchaning joriy koordinatasi
        cursor_pos = self.mapFromGlobal(QCursor.pos())

        # 2. Lampalar
        for b in self.bulbs:
            x, y = b["x"], b["y"]
            cord = b["cord_len"]

            # Kursor lampaga yaqin bo'lsa, o'sha joyni bo'sh qoldiramiz
            dx = cursor_pos.x() - x
            dy = cursor_pos.y() - (y + cord + 10)
            if math.hypot(dx, dy) < self.hide_radius:
                continue

            angle = b["sway_amp"] * math.sin(self.time * 0.9 + b["sway_phase"])
            r, g, bl = b["color"]

            painter.save()
            painter.translate(x, y)
            painter.rotate(angle)

            painter.setPen(QPen(QColor(35, 37, 42, 235), 2.0))
            painter.drawLine(QPointF(0, 0), QPointF(0, cord))

            if b["is_on"]:
                glow_radius = 42
                glow_center = QPointF(0, cord + 18)
                glow = QRadialGradient(glow_center, glow_radius)
                glow.setColorAt(0.0, QColor(r, g, bl, 175))
                glow.setColorAt(0.35, QColor(r, g, bl, 75))
                glow.setColorAt(0.7, QColor(r, g, bl, 20))
                glow.setColorAt(1.0, QColor(r, g, bl, 0))
                painter.setBrush(glow)
                painter.setPen(Qt.NoPen)
                painter.drawEllipse(glow_center, glow_radius, glow_radius)

            sock_grad = QLinearGradient(-6, cord, 6, cord)
            sock_grad.setColorAt(0.0, QColor(28, 30, 34))
            sock_grad.setColorAt(0.45, QColor(85, 90, 98))
            sock_grad.setColorAt(1.0, QColor(22, 24, 28))
            painter.setBrush(sock_grad)
            painter.setPen(QPen(QColor(18, 18, 22, 200), 0.8))
            painter.drawRoundedRect(-6, int(cord - 1), 12, 10, 2, 2)

            painter.setPen(QPen(QColor(115, 120, 130, 95), 0.7))
            painter.drawLine(-5, int(cord + 2), 5, int(cord + 2))
            painter.drawLine(-5, int(cord + 6), 5, int(cord + 6))

            bulb_path = QPainterPath()
            top_y = cord + 8
            bulb_path.moveTo(-5, top_y)
            bulb_path.cubicTo(-10, top_y + 6, -10.5, top_y + 18, 0, top_y + 22)
            bulb_path.cubicTo(10.5, top_y + 18, 10, top_y + 6, 5, top_y)
            bulb_path.closeSubpath()

            core_grad = QRadialGradient(QPointF(0, top_y + 10), 13)
            if b["is_on"]:
                cr = min(255, int(r + (255 - r) * 0.85))
                cg = min(255, int(g + (255 - g) * 0.85))
                cb = min(255, int(bl + (255 - bl) * 0.8))
                core_grad.setColorAt(0.0, QColor(cr, cg, cb, 250))
                core_grad.setColorAt(0.45, QColor(r, g, bl, 240))
                core_grad.setColorAt(1.0, QColor(int(r * 0.5), int(g * 0.5), int(bl * 0.5), 215))
            else:
                core_grad.setColorAt(0.0, QColor(int(r * 0.35), int(g * 0.35), int(bl * 0.35), 160))
                core_grad.setColorAt(1.0, QColor(int(r * 0.15), int(g * 0.15), int(bl * 0.15), 130))

            painter.setBrush(core_grad)
            painter.setPen(QPen(QColor(r, g, bl, 150 if b["is_on"] else 60), 0.9))
            painter.drawPath(bulb_path)

            fil_alpha = 250 if b["is_on"] else 60
            painter.setPen(QPen(QColor(255, 250, 230, fil_alpha), 1.3))
            painter.drawLine(QPointF(-2.3, top_y + 3.5), QPointF(-1.7, top_y + 10.5))
            painter.drawLine(QPointF(2.3, top_y + 3.5), QPointF(1.7, top_y + 10.5))
            painter.drawLine(QPointF(-1.7, top_y + 10.5), QPointF(1.7, top_y + 10.5))

            spec_path = QPainterPath()
            spec_path.moveTo(-4.8, top_y + 5)
            spec_path.quadTo(-6.8, top_y + 10, -4.0, top_y + 14.5)
            painter.setPen(QPen(QColor(255, 255, 255, 185 if b["is_on"] else 80), 1.6, Qt.SolidLine, Qt.RoundCap))
            painter.setBrush(Qt.NoBrush)
            painter.drawPath(spec_path)

            painter.restore()


def create_tray_icon():
    pixmap = QPixmap(32, 32)
    pixmap.fill(Qt.transparent)
    p = QPainter(pixmap)
    p.setRenderHint(QPainter.Antialiasing)
    p.setBrush(QColor(255, 200, 110))
    p.setPen(Qt.NoPen)
    p.drawEllipse(6, 6, 20, 20)
    p.end()
    return QIcon(pixmap)


if __name__ == "__main__":
    signal.signal(signal.SIGINT, signal.SIG_DFL)

    app = QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(False)

    garland = RealisticGarland()
    garland.show()

    if QSystemTrayIcon.isSystemTrayAvailable():
        tray = QSystemTrayIcon(create_tray_icon(), app)
        tray.setToolTip("Linux Garland (Yangi yil chiroqlari)")

        menu = QMenu()
        toggle_action = QAction("Yashirish / Ko'rsatish", menu)
        toggle_action.triggered.connect(garland.toggle_visibility)
        menu.addAction(toggle_action)

        pause_action = QAction("To'xtatish / Davom ettirish", menu)
        pause_action.triggered.connect(garland.toggle_pause)
        menu.addAction(pause_action)

        menu.addSeparator()
        quit_action = QAction("Chiqish", menu)
        quit_action.triggered.connect(app.quit)
        menu.addAction(quit_action)

        tray.setContextMenu(menu)
        tray.show()

    sys.exit(app.exec_())