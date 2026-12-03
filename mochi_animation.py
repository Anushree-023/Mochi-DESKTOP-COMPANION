
import sys
import os

from PySide6.QtWidgets import QApplication, QLabel
from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QPixmap, QTransform
from PySide6.QtNetwork import QLocalServer

folder = os.path.expanduser("~/Mochi")
frames_folder = os.path.join(folder, "transparent_frames")
poses_folder = os.path.join(folder, "transparent_poses")

app = QApplication(sys.argv)

# Load walking animation
walking_frames = []

for i in range(1, 121):
    path = os.path.join(frames_folder, f"frame_{i:03d}.png")
    image = QPixmap(path)

    if image.isNull():
        print(f"Missing walking frame: {path}")
        sys.exit()

    walking_frames.append(image.scaled(
        260, 360,
        Qt.AspectRatioMode.KeepAspectRatio,
        Qt.TransformationMode.SmoothTransformation
    ))

# Load original 12 poses
poses = []

for i in range(1, 13):
    path = os.path.join(poses_folder, f"pose_{i}.png")
    image = QPixmap(path)

    if image.isNull():
        print(f"Missing pose: {path}")
        sys.exit()

    poses.append(image.scaled(
        260, 360,
        Qt.AspectRatioMode.KeepAspectRatio,
        Qt.TransformationMode.SmoothTransformation
    ))

# Mochi window
mochi = QLabel()
mochi.setWindowFlags(
    Qt.WindowType.FramelessWindowHint |
    Qt.WindowType.WindowStaysOnTopHint |
    Qt.WindowType.Window
)
mochi.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)

current_frame = 0
pose_index = 0
direction = 1
speed = 3
posing = False

screen_width = app.primaryScreen().geometry().width()

def animate():
    global current_frame, direction

    if posing:
        return

    image = walking_frames[current_frame]

    if direction == -1:
        image = image.transformed(QTransform().scale(-1, 1))

    mochi.setPixmap(image)
    current_frame = (current_frame + 1) % len(walking_frames)

    x = mochi.x() + speed * direction

    if x + mochi.width() >= screen_width:
        direction = -1
        x = screen_width - mochi.width()

    elif x <= 0:
        direction = 1
        x = 0

    mochi.move(x, mochi.y())

def mousePressEvent(event):
    global posing, pose_index

    if event.button() == Qt.MouseButton.LeftButton:
        posing = True

        if pose_index < len(poses):
            mochi.resize(poses[pose_index].size())
            mochi.setPixmap(poses[pose_index])
            pose_index += 1
        else:
            pose_index = 0
            posing = False
            mochi.resize(walking_frames[0].size())
            mochi.setPixmap(walking_frames[current_frame])
mochi.mousePressEvent = mousePressEvent

mochi.setPixmap(walking_frames[0])
mochi.resize(walking_frames[0].size())
mochi.move(0, 200)
mochi.show()

# Speech bubble
bubble = QLabel("")
bubble.hide()
bubble.setWindowFlags(
    Qt.WindowType.FramelessWindowHint |
    Qt.WindowType.WindowStaysOnTopHint |
    Qt.WindowType.Tool
)
bubble.setStyleSheet("""
    background-color: #fff2cc;
    color: #333333;
    border: 2px solid #555555;
    border-radius: 15px;
    padding: 12px;
    font-size: 15px;
    font-weight: bold;
""")
bubble.setWordWrap(True)
bubble.setFixedWidth(220)

def show_message(message):
    bubble.setText(message)
    bubble.adjustSize()
    bubble.move(mochi.x() - 230, mochi.y() + 40)
    bubble.show()
    QTimer.singleShot(5000, bubble.hide)

# Reminder receiver
server = QLocalServer()
QLocalServer.removeServer("MochiReminder")

def handle_connection():
    socket = server.nextPendingConnection()
    if socket:
        socket.waitForReadyRead(1000)
        message = bytes(socket.readAll()).decode("utf-8")
        show_message(message)
        socket.disconnectFromServer()

server.newConnection.connect(handle_connection)
server.listen("MochiReminder")

# Animation timer
timer = QTimer()
timer.timeout.connect(animate)
timer.start(83)

sys.exit(app.exec())