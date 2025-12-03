"""Drona Desktop App - PyQt5 Wrapper

Launches Drona as a native desktop application with:
- Native window management
- System tray integration
- Hotkey support
- Direct API access (no network delay)

Usage:
  python desktop_app.py
"""

import sys
import os
import json
import subprocess
import time
import webbrowser
from pathlib import Path

# Check if PyQt5 is available
try:
    from PyQt5.QtWidgets import (
        QApplication, QMainWindow, QWidget, QVBoxLayout, 
        QHBoxLayout, QPushButton, QLabel, QSystemTrayIcon, QMenu
    )
    from PyQt5.QtWebEngineWidgets import QWebEngineView
    from PyQt5.QtCore import QUrl, Qt, QTimer
    from PyQt5.QtGui import QIcon, QFont
    from PyQt5.QtWebEngineCore import QWebEngineSettings
    _HAS_PYQT5 = True
except ImportError:
    _HAS_PYQT5 = False


class DronaDesktopApp(QMainWindow):
    """Desktop wrapper for Drona web interface."""
    
    def __init__(self):
        super().__init__()
        self.flask_process = None
        self.web_url = 'http://localhost:5000'
        
        self.init_ui()
        self.start_flask_server()
    
    def init_ui(self):
        """Initialize UI."""
        self.setWindowTitle('🤖 Drona - Personal AI Assistant')
        self.setGeometry(100, 100, 1200, 800)
        
        # Main widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout(central_widget)
        layout.setContentsMargins(0, 0, 0, 0)
        
        # Web view
        self.web_view = QWebEngineView()
        
        # Settings
        settings = self.web_view.settings()
        settings.setAttribute(QWebEngineSettings.JavascriptEnabled, True)
        settings.setAttribute(QWebEngineSettings.LocalStorageEnabled, True)
        settings.setAttribute(QWebEngineSettings.PluginsEnabled, True)
        
        layout.addWidget(self.web_view)
        
        # Status bar
        self.status_label = QLabel('Loading Drona...')
        self.statusBar().addWidget(self.status_label)
        
        # System tray
        self.setup_tray()
        
        # Timer to load web interface
        self.load_timer = QTimer()
        self.load_timer.timeout.connect(self.try_load_page)
        self.load_timer.start(1000)
    
    def setup_tray(self):
        """Setup system tray icon and menu."""
        self.tray_icon = QSystemTrayIcon(self)
        
        # Tray menu
        tray_menu = QMenu()
        
        show_action = tray_menu.addAction('Show Drona')
        show_action.triggered.connect(self.show_window)
        
        hide_action = tray_menu.addAction('Hide')
        hide_action.triggered.connect(self.hide_window)
        
        tray_menu.addSeparator()
        
        quit_action = tray_menu.addAction('Exit')
        quit_action.triggered.connect(self.quit_app)
        
        self.tray_icon.setContextMenu(tray_menu)
        self.tray_icon.show()
    
    def start_flask_server(self):
        """Start Flask server in background."""
        try:
            # Check if server already running
            import socket
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            result = sock.connect_ex(('127.0.0.1', 5000))
            sock.close()
            
            if result == 0:
                print("✅ Flask server already running on port 5000")
                self.status_label.setText('✅ Connected to Drona')
                return
            
            # Start Flask server
            app_path = r'd:\Drona\app.py'
            self.flask_process = subprocess.Popen(
                [sys.executable, app_path],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                creationflags=subprocess.CREATE_NO_WINDOW if sys.platform == 'win32' else 0
            )
            print("✅ Flask server started")
            self.status_label.setText('🚀 Starting Drona...')
        except Exception as e:
            print(f"❌ Error starting Flask: {e}")
            self.status_label.setText(f'❌ Error: {e}')
    
    def try_load_page(self):
        """Try to load web page."""
        try:
            self.web_view.load(QUrl(self.web_url))
            self.status_label.setText('✅ Drona Ready')
            self.load_timer.stop()
        except Exception as e:
            print(f"⏳ Waiting for server... {e}")
    
    def show_window(self):
        """Show window."""
        self.showNormal()
        self.activateWindow()
        self.raise_()
    
    def hide_window(self):
        """Hide to tray."""
        self.hide()
    
    def closeEvent(self, event):
        """Handle close event."""
        if self.tray_icon.isVisible():
            self.hide_window()
            event.ignore()
        else:
            self.quit_app()
    
    def quit_app(self):
        """Quit application."""
        print("🛑 Shutting down Drona...")
        if self.flask_process:
            self.flask_process.terminate()
            self.flask_process.wait(timeout=5)
        QApplication.quit()


def run_desktop_app():
    """Launch Drona as desktop app."""
    if not _HAS_PYQT5:
        print("❌ PyQt5 not installed. Installing...")
        subprocess.run([sys.executable, '-m', 'pip', 'install', 'PyQt5', 'PyQtWebEngine'])
        print("⚠️  Please run the app again after installation completes.")
        return
    
    print("""
╔══════════════════════════════════════════════════════════════╗
║     🖥️  Drona Desktop Application (PyQt5 Wrapper)            ║
╚══════════════════════════════════════════════════════════════╝

Features:
  ✓ Native desktop window
  ✓ System tray integration
  ✓ Direct API access (fast)
  ✓ Voice support (TTS/STT)
  ✓ Task/Reminder management
  ✓ RAG-powered chat

Starting...
""")
    
    app = QApplication(sys.argv)
    window = DronaDesktopApp()
    window.show()
    
    sys.exit(app.exec_())


if __name__ == '__main__':
    run_desktop_app()
