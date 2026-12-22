from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QCheckBox
from PySide6.QtCore import Qt
from src.qt_interface.qt_styling import dark


def create_appearance_settings_tab(globs):
    """
    Create the Appearance Settings tab for Qt interface.
    Returns a QWidget that can be added directly to the tab widget.
    """

    # Main Widget
    tab_widget = QWidget()
    layout = QVBoxLayout(tab_widget)
    layout.setContentsMargins(20, 20, 20, 20)
    layout.setSpacing(20)
    layout.setAlignment(Qt.AlignTop)

    # Title
    title = QLabel("Appearance")
    title.setStyleSheet("font-size: 18px; font-weight: bold; color: white; margin-bottom: 10px;")
    layout.addWidget(title)

    # Render Pearl's Chat Bubbles
    globs.render_bubbles_checkbox = QCheckBox("Render Pearl's Chat Bubbles")
    globs.render_bubbles_checkbox.setStyleSheet(dark.settings_checkbox)
    globs.render_bubbles_checkbox.setToolTip("When enabled, Pearl's replies get a bubble background behind the text")
    globs.render_bubbles_checkbox.setChecked(globs.render_bubbles)
    layout.addWidget(globs.render_bubbles_checkbox)

    return tab_widget
