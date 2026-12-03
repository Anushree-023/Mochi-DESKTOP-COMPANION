import sys
import os
import math

from PySide6.QtWidgets import (
    QApplication, QWidget, QLabel, QTextEdit,
    QLineEdit, QPushButton, QVBoxLayout,
    QHBoxLayout, QFrame
)
from PySide6.QtGui import QPainter, QPixmap
from PySide6.QtCore import (
    Qt, QTimer, QRectF, QThread, Signal
)

from mochi_brain import get_reply
from mochi_listen import listen
import re

def remove_emojis(text):
    emoji_pattern = re.compile(
        "["
        "\U0001F300-\U0001F5FF"
        "\U0001F600-\U0001F64F"
        "\U0001F680-\U0001F6FF"
        "\U0001F700-\U0001F77F"
        "\U0001F780-\U0001F7FF"
        "\U0001F800-\U0001F8FF"
        "\U0001F900-\U0001F9FF"
        "\U0001FA00-\U0001FAFF"
        "\U00002600-\U000027BF"
        "\U0000FE00-\U0000FE0F"
        "\U0000200D"
        "]+",
        flags=re.UNICODE
    )

    return emoji_pattern.sub("", text)

class ReplyWorker(QThread):
    finished = Signal(str)

    def __init__(self, messages):
        super().__init__()
        self.messages = messages

    def run(self):
        try:
            answer = get_reply(self.messages)
            self.finished.emit(answer)
        except Exception as error:
            self.finished.emit(f"Mochi couldn't connect: {error}")


class Character(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)

        folder = os.path.dirname(os.path.abspath(__file__))
        self.character = QPixmap(os.path.join(folder, "mochi.png"))

        self.phase = 0
        self.drag_position = None

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.animate)
        self.timer.start(40)

    def animate(self):
        self.phase += 1
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(
            QPainter.RenderHint.SmoothPixmapTransform
        )

        bob = math.sin(self.phase * 0.06) * 4

        painter.drawPixmap(
            QRectF(0, bob, 300, 430),
            self.character,
            self.character.rect()
        )
        painter.end()

    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.drag_position = (
                event.globalPosition().toPoint()
                - self.window().frameGeometry().topLeft()
            )

    def mouseMoveEvent(self, event):
        if self.drag_position is not None:
            if event.buttons() & Qt.MouseButton.LeftButton:
                self.window().move(
                    event.globalPosition().toPoint()
                    - self.drag_position
                )

    def mouseReleaseEvent(self, event):
        self.drag_position = None


class Mochi(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Mochi")
        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint|
            Qt.WindowType.WindowStaysOnTopHint
        )
        self.setAttribute(
            Qt.WidgetAttribute.WA_TranslucentBackground
        )

        self.history = []
        self.worker = None

        self.setFixedSize(650, 430)

        main_layout = QHBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(5)

        self.pet = Character()
        self.pet.setFixedSize(300, 430)
        main_layout.addWidget(self.pet)

        self.chat = QFrame()
        self.chat.setStyleSheet("""
            QFrame {
                background-color: #fff4e8;
                border-radius: 22px;
            }
        """)

        chat_layout = QVBoxLayout(self.chat)
        chat_layout.setContentsMargins(15, 15, 15, 15)

        title = QLabel("Mochi says hello! ♡")
        title.setStyleSheet(
            "font-size: 20px; font-weight: bold; color: #80534b;"
        )

        self.messages = QTextEdit()
        self.messages.setReadOnly(True)
        self.messages.setPlaceholderText(
            "Our conversations will appear here..."
        )
        self.messages.setStyleSheet("""
            QTextEdit {
                background: white;
                border: none;
                border-radius: 14px;
                padding: 10px;
                font-size: 14px;
                color: #59443f;
            }
        """)

        self.input = QLineEdit()
        self.input.setPlaceholderText("Talk to Mochi...")
        self.input.setStyleSheet("""
            QLineEdit {
                background: white;
                border: 1px solid #e8c9b9;
                border-radius: 12px;
                padding: 10px;
                font-size: 14px;
                color: #59443f;
            }
        """)
        self.input.returnPressed.connect(self.send_message)

        self.send_button = QPushButton("Send ♡")
        self.send_button.setStyleSheet("""
            QPushButton {
                background: #e9a6a0;
                color: white;
                border: none;
                border-radius: 12px;
                padding: 10px;
                font-weight: bold;
            }
            QPushButton:hover {
                background: #d98d89;
            }
        """)
        self.send_button.clicked.connect(self.send_message)

        chat_layout.addWidget(title)
        chat_layout.addWidget(self.messages)
        chat_layout.addWidget(self.input)
        chat_layout.addWidget(self.send_button)

        main_layout.addWidget(self.chat)

        self.messages.append(
            "Mochi: Hiii! I'm here. Talk to me! ♡"
        )

    def send_message(self):
        text = self.input.text().strip()

        if not text or (
            self.worker is not None and self.worker.isRunning()
        ):
            return

        self.input.clear()
        self.messages.append(f"You: {text}")

        self.history.append({
            "role": "user",
            "content": text
        })

        self.messages.append("Mochi is thinking...")
        self.send_button.setEnabled(False)

        self.worker = ReplyWorker(self.history.copy())
        self.worker.finished.connect(self.receive_reply)
        self.worker.start()

    def receive_reply(self, answer):
        self.messages.append(f"Mochi: {answer}")

        from mochi_voice import speak
        clean_answer = remove_emojis(answer)
        speak(clean_answer)

        self.history.append({
            "role": "assistant",
            "content": answer
        })

        self.send_button.setEnabled(True)
        self.input.setFocus()
app = QApplication(sys.argv)
mochi = Mochi()
mochi.show()
sys.exit(app.exec())