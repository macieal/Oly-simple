from PySide6.QtWidgets import *
import sys
import os
from PySide6.QtWebEngineWidgets import *
from PySide6.QtCore import *
from PySide6.QtGui import QAction

print("Coisas.")

class Config(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Settings")
        self.setFixedSize(50, 25)
        layout = QVBoxLayout()

        self.label = QLabel("W janela")
        layout.addWidget(self.label)
        self.setLayout(layout)

class MainWindow(QMainWindow):
    home = "assets/home.html"
    def go_home(self):
        tope = os.path.abspath(self.home)
        self.browser.setUrl(QUrl.fromLocalFile(tope))

    def go_url(self):
        url = self.url_bar.text()
        self.browser.setUrl(QUrl(url))

    def update_url(self, url):
        self.url_bar.setText(url.toString())

    def config(self, checked):
        self.w = Config()
        self.w.show()

    def __init__(self):
        super(MainWindow, self).__init__()
        self.browser = QWebEngineView()
        
        tope = os.path.abspath(self.home)
        self.browser.setUrl(QUrl.fromLocalFile(tope))
        
        self.setCentralWidget(self.browser)
        self.showMaximized()
        navbar = QToolBar()
        self.addToolBar(navbar)
        
        back_btn = QAction("<", self)
        back_btn.triggered.connect(self.browser.back)
        navbar.addAction(back_btn)

        refresh_btn = QAction("⟳", self)
        refresh_btn.triggered.connect(self.browser.reload)
        navbar.addAction(refresh_btn)

        home_btn = QAction("⌂", self)
        home_btn.triggered.connect(self.go_home)
        navbar.addAction(home_btn)

        forward_btn = QAction(">", self)
        forward_btn.triggered.connect(self.browser.forward)
        navbar.addAction(forward_btn)

        self.label = QLabel("https://")
        navbar.addWidget(self.label)

        self.url_bar = QLineEdit()
        self.url_bar.returnPressed.connect(self.go_url)
        navbar.addWidget(self.url_bar)
        self.browser.urlChanged.connect(self.update_url)

        btn_configs = QAction("=", self)
        btn_configs.triggered.connect(self.config)
        navbar.addAction(btn_configs)
        #segredo: q+g = casal perfeito?

        self.setStyleSheet("""
        QMainWindow{
            background-color: rgba(24, 26, 27, 1.0);
        }
        QToolButton{
            background-color: rgba(44, 49, 54, 1.0);
            color: white;
            padding: 8px 12px;
            border-radius: 6px;
        }
        QToolButton:hover{
            background-color: rgba(55, 55, 55, 0.68);
        }
        QToolBar{
            background-color: rgba(24, 26, 27, 1.0);
            border-bottom: 2px solid #313244;
            spacing: 8px;
            padding: 8px 16px;
        }
        QLineEdit {
            background-color: rgba(44, 44, 44, 0.68);
            color: white;
        }
        QLabel{
            color: rgba(228, 224, 218, 0.95);
        }
        """)
    
app = QApplication(sys.argv)
QApplication.setApplicationName("Oly")
windows = MainWindow()
app.exec()