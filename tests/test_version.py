import os
os.environ["QT_QPA_PLATFORM"] = "offscreen"
import unittest
from PySide6.QtWidgets import QApplication, QLabel
from app.ui.main_window import MainWindow
from app.version import VERSION, VERSION_TAG


class VersionTests(unittest.TestCase):
    def test_version_is_stable_when_title_changes(self):
        app = QApplication.instance() or QApplication([])
        self.assertEqual(VERSION_TAG, "v" + VERSION)
        self.assertRegex(VERSION, r"^\d+\.\d+\.\d+$")
        window = MainWindow()
        try:
            self.assertIn(VERSION_TAG, window.windowTitle())
            self.assertEqual(window.findChild(QLabel, "badge").text(), VERSION_TAG)
            for dirty in (True, False):
                window.dirty = dirty
                window.refresh_title()
                self.assertIn(VERSION_TAG, window.windowTitle())
                self.assertEqual(window.windowTitle().startswith("* "), dirty)
        finally:
            window.dirty = False
            window.close()
