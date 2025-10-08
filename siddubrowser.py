from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QLineEdit, QVBoxLayout, QHBoxLayout,
    QWidget, QPushButton, QComboBox, QLabel
)
from PyQt5.QtWebEngineWidgets import QWebEngineView
from PyQt5.QtCore import QUrl
from PyQt5.QtGui import QPixmap
import sys

class ModernBrowser(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Siddu Browser 🌐")
        self.resize(1200, 800)

        # --- Web Engine ---
        self.browser = QWebEngineView()
        self.browser.setUrl(QUrl("https://www.google.com"))

        # --- Navigation Buttons ---
        self.back_button = QPushButton("⮜")
        self.forward_button = QPushButton("⮞")
        self.reload_button = QPushButton("⟳")
        self.search_button = QPushButton("🔍")

        self.back_button.clicked.connect(self.browser.back)
        self.forward_button.clicked.connect(self.browser.forward)
        self.reload_button.clicked.connect(self.browser.reload)
        self.search_button.clicked.connect(self.search)

        # --- Search Bar & Engine ---
        self.engine_box = QComboBox()
        self.engine_box.addItems(["Google", "DuckDuckGo", "Bing"])

        self.search_bar = QLineEdit()
        self.search_bar.setPlaceholderText("Search or enter URL...")
        self.search_bar.returnPressed.connect(self.search)

        # --- Logo ---
        logo_label = QLabel()
        pixmap = QPixmap("siddu_logo_icon.png")  # Make sure this path is correct
        pixmap = pixmap.scaledToHeight(50)       # Adjust height
        logo_label.setPixmap(pixmap)
        logo_label.setFixedHeight(50)

        # --- Layout for top bar ---
        top_bar = QHBoxLayout()
        top_bar.addWidget(logo_label)
        top_bar.addWidget(self.back_button)
        top_bar.addWidget(self.forward_button)
        top_bar.addWidget(self.reload_button)
        top_bar.addWidget(self.engine_box)
        top_bar.addWidget(self.search_bar)
        top_bar.addWidget(self.search_button)
        top_bar.setSpacing(10)
        top_bar.setContentsMargins(10,10,10,10)

        # --- Main Layout ---
        layout = QVBoxLayout()
        layout.addLayout(top_bar)
        layout.addWidget(self.browser)

        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)

        # --- Modern QSS Styling ---
        self.setStyleSheet("""
            QMainWindow {
                background-color: #f8f9fa;
            }
            QPushButton {
                background-color: #e0e0e0;
                border: none;
                padding: 6px 10px;
                border-radius: 8px;
                font-size: 16px;
            }
            QPushButton:hover {
                background-color: #d0d0d0;
            }
            QLineEdit {
                background-color: #ffffff;
                border: 1px solid #ccc;
                border-radius: 12px;
                padding: 8px 10px;
                font-size: 14px;
            }
            QComboBox {
                background-color: #ffffff;
                border: 1px solid #ccc;
                border-radius: 8px;
                padding: 5px;
                font-size: 13px;
            }
        """)

    # --- Search Function ---
    def search(self):
        query = self.search_bar.text().strip()
        engine = self.engine_box.currentText()

        if "." in query:
            if not query.startswith("http"):
                query = "https://" + query
            url = QUrl(query)
        else:
            if engine == "Google":
                url = QUrl(f"https://www.google.com/search?q={query}")
            elif engine == "DuckDuckGo":
                url = QUrl(f"https://duckduckgo.com/?q={query}")
            else:
                url = QUrl(f"https://www.bing.com/search?q={query}")

        self.browser.setUrl(url)

# --- Run the Browser ---
app = QApplication(sys.argv)
window = ModernBrowser()
window.show()
sys.exit(app.exec_())
