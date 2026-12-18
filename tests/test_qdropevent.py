import unittest

from AnyQt.QtWidgets import QApplication
from AnyQt.QtCore import QMimeData, QPoint, QPointF, QT_VERSION, Qt


def make_drop_event(pos, buttons, modifiers):
    """Construct a QDropEvent across Qt5/Qt6 bindings."""
    from AnyQt.QtGui import QDropEvent
    if (QT_VERSION >> 16) >= 6:
        return QDropEvent(
            QPointF(pos), Qt.DropAction.CopyAction,
            QMimeData(), buttons, modifiers,
        )
    else:
        return QDropEvent(
            pos, Qt.CopyAction,
            QMimeData(), buttons, modifiers,
        )


class TestQDropEventAccessors(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        super().setUpClass()
        app = QApplication.instance()
        if app is None:
            app = QApplication([])
        cls.app = app

    @classmethod
    def tearDownClass(cls) -> None:
        cls.app = None
        super().tearDownClass()

    def test_position_and_legacy_posF(self):
        event = make_drop_event(QPoint(12, 34), Qt.NoButton, Qt.NoModifier)
        self.assertEqual(event.position(), QPointF(12, 34))
        self.assertEqual(event.posF(), QPointF(12, 34))

    def test_buttons_and_legacy_mouseButtons(self):
        event = make_drop_event(
            QPoint(0, 0), Qt.LeftButton, Qt.ShiftModifier
        )
        self.assertEqual(event.buttons(), Qt.LeftButton)
        self.assertEqual(event.mouseButtons(), Qt.LeftButton)

    def test_modifiers_and_legacy_keyboardModifiers(self):
        event = make_drop_event(
            QPoint(0, 0), Qt.NoButton, Qt.ControlModifier
        )
        self.assertEqual(event.modifiers(), Qt.ControlModifier)
        self.assertEqual(event.keyboardModifiers(), Qt.ControlModifier)

    def test_accessors_are_callable_on_class(self):
        from AnyQt.QtGui import QDropEvent
        for name in ("position", "buttons", "modifiers",
                     "posF", "mouseButtons", "keyboardModifiers"):
            self.assertTrue(callable(getattr(QDropEvent, name)))


if __name__ == "__main__":
    unittest.main()
