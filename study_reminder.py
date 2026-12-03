
import sys

from PySide6.QtWidgets import (
    QApplication, QWidget, QLabel, QVBoxLayout,
    QPushButton, QSpinBox, QCheckBox, QLineEdit
)
from PySide6.QtCore import Qt, QTimer
from PySide6.QtNetwork import QLocalSocket

app = QApplication(sys.argv)

window = QWidget()
window.setWindowTitle("Mochi Study Timer")
window.setFixedSize(340, 250)
window.setWindowFlags(Qt.WindowType.WindowStaysOnTopHint)

layout = QVBoxLayout()

title = QLabel("📚 Mochi's Study Reminder")
title.setAlignment(Qt.AlignmentFlag.AlignCenter)

minutes = QSpinBox()
minutes.setRange(1, 180)
minutes.setValue(25)
minutes.setSuffix(" minutes")

custom_message = QLineEdit()
custom_message.setPlaceholderText("Type your own reminder...")

status = QLabel("Choose when Mochi should remind you!")
status.setAlignment(Qt.AlignmentFlag.AlignCenter)
status.setWordWrap(True)

repeat_checkbox = QCheckBox("Repeat reminder")
repeat_checkbox.setChecked(False)

start_button = QPushButton("Start Timer")
stop_button = QPushButton("Stop Timer")

timer = QTimer()
timer.setSingleShot(True)

def remind():
    message = custom_message.text().strip()

    if not message:
        message = "Heyyy! 💗 Time to study!"

    socket = QLocalSocket()
    socket.connectToServer("MochiReminder")

    if socket.waitForConnected(2000):
        socket.write(message.encode("utf-8"))
        socket.waitForBytesWritten(2000)
        socket.disconnectFromServer()
        status.setText("Mochi is reminding you! 💗")
    else:
        status.setText("Mochi isn't running yet!")

    if repeat_checkbox.isChecked():
        timer.start(minutes.value() * 60 * 1000)

def start_timer():
    timer.start(minutes.value() * 60 * 1000)
    status.setText("Mochi is keeping track! ✨")

def stop_timer():
    timer.stop()
    status.setText("Timer stopped.")

timer.timeout.connect(remind)
start_button.clicked.connect(start_timer)
stop_button.clicked.connect(stop_timer)

layout.addWidget(title)
layout.addWidget(minutes)
layout.addWidget(repeat_checkbox)
layout.addWidget(custom_message)
layout.addWidget(status)
layout.addWidget(start_button)
layout.addWidget(stop_button)

window.setLayout(layout)
window.show()

sys.exit(app.exec())
