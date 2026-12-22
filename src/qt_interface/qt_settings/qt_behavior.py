from PySide6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QCheckBox
)
from PySide6.QtCore import Qt
from src.qt_interface.qt_styling import dark


def create_behavior_settings_tab(globs):
    """
    Create the Behavior Settings tab for Qt interface.
    Returns a QWidget that can be added directly to the tab widget.
    """

    # Main Widget
    tab_widget = QWidget()
    layout = QVBoxLayout(tab_widget)
    layout.setContentsMargins(20, 20, 20, 20)
    layout.setSpacing(20)
    layout.setAlignment(Qt.AlignTop)

    # Title
    title = QLabel("Behavior")
    title.setStyleSheet("font-size: 18px; font-weight: bold; color: white; margin-bottom: 10px;")
    layout.addWidget(title)

    # Generate Chat Titles
    globs.generate_titles_checkbox = QCheckBox("Generate Chat Titles")
    globs.generate_titles_checkbox.setStyleSheet(dark.settings_checkbox)
    globs.generate_titles_checkbox.setToolTip("When enabled, Pearl will generate chat titles for you")
    globs.generate_titles_checkbox.setChecked(globs.generate_titles)
    layout.addWidget(globs.generate_titles_checkbox)

    # Ignore VRAM
    globs.ignore_vram_checkbox = QCheckBox("Ignore VRAM Limit")
    globs.ignore_vram_checkbox.setStyleSheet(dark.settings_checkbox)
    globs.ignore_vram_checkbox.setToolTip(
        f"When enabled on GPU-ready systems,\nVRAM + RAM will both be taken into account,\nsacrificing speed for longer conversation length"
    )
    globs.ignore_vram_checkbox.setChecked(globs.ignore_vram)
    layout.addWidget(globs.ignore_vram_checkbox)

    # Scroll to Bottom Automatically
    globs.auto_scroll_checkbox = QCheckBox("Auto Scroll")
    globs.auto_scroll_checkbox.setStyleSheet(dark.settings_checkbox)
    globs.auto_scroll_checkbox.setToolTip("When enabled, the chat box scrolls automatically when Pearl types")
    globs.auto_scroll_checkbox.setChecked(globs.auto_scroll)
    layout.addWidget(globs.auto_scroll_checkbox)

    return tab_widget
