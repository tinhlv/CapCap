"""Qt stylesheet for the main video editor."""

EDITOR_STYLESHEET = """
            QMainWindow {
                background-color: #07080f;
            }
            QWidget {
                color: #c8d8e8;
                font-family: 'Segoe UI', Arial, sans-serif;
            }
            #centralWidget {
                background-color: #07080f;
            }
            #leftPanelArea {
                background-color: #09090e;
                border-right: 1px solid #141620;
            }
            #leftPanelContainer {
                background-color: #09090e;
            }
            #rightPanel {
                background-color: #07080f;
            }
            QGroupBox {
                border: none;
                border-radius: 0px;
                margin-top: 0px;
                font-weight: bold;
                color: #d0e0f0;
                background-color: transparent;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 12px;
                padding: 0 6px;
                color: #4ecdc4;
            }
            QFrame#heroCard, QFrame#statusCard, QFrame#sideInfoCard {
                background-color: #0a0b14;
                border: 1px solid #161828;
                border-radius: 10px;
            }
            QFrame#audioSourcePanel {
                background-color: #0c0d18;
                border: 1px solid #1a1e30;
                border-radius: 8px;
            }
            QLabel#audioSourceTitle {
                color: #e0f0ff;
                font-weight: 700;
            }
            QFrame#subtitleInspectorHandle {
                background-color: #0a0b14;
                border: 1px solid #161828;
                border-left: none;
                border-top-right-radius: 10px;
                border-bottom-right-radius: 10px;
            }
            QPushButton#subtitleInspectorHandleBtn {
                background-color: #0d0e18;
                color: #4ecdc4;
                border: 1px solid #1e3030;
                border-right: none;
                border-top-left-radius: 999px;
                border-bottom-left-radius: 999px;
                border-top-right-radius: 0px;
                border-bottom-right-radius: 0px;
                font-size: 20px;
                font-weight: 900;
                padding: 0px;
            }
            QPushButton#subtitleInspectorHandleBtn:hover {
                background-color: #121520;
                border-color: #2a5050;
            }
            QPushButton#sidebarCollapseTab, QPushButton#inspectorCollapseTab {
                background-color: #0d0e18;
                color: #4ecdc4;
                border: 1px solid #161828;
                border-radius: 3px;
                font-size: 10px;
                font-weight: 900;
                padding: 0px;
                min-width: 16px;
                max-width: 16px;
            }
            QPushButton#sidebarCollapseTab:hover, QPushButton#inspectorCollapseTab:hover {
                background-color: #121520;
                border-color: #2a5050;
            }
            QLabel#heroTitle {
                font-size: 16px;
                font-weight: 700;
                color: #e8f0f8;
            }
            QLabel#heroBody, QLabel#statusBody, QLabel#helperLabel, QLabel#previewContextLabel {
                color: #7a8898;
                line-height: 1.35em;
            }
            QLabel#helperLabel[filterModified="true"] {
                color: #4ecdc4;
                font-weight: 700;
            }
            QLabel#sectionTitle {
                font-size: 11px;
                font-weight: 700;
                color: #4ecdc4;
            }
            QLabel#timingChip {
                background-color: #0d1a1a;
                color: #4ecdc4;
                border: 1px solid #1e4040;
                border-radius: 999px;
                padding: 3px 8px;
                font-size: 10px;
                font-weight: 700;
            }
            QLabel#statusHeadline {
                font-size: 13px;
                font-weight: 600;
                color: #c8d8e8;
            }
            QLabel#statusPill {
                background-color: #0d1a1a;
                color: #4ecdc4;
                border: 1px solid #1e4040;
                border-radius: 999px;
                padding: 3px 8px;
                font-size: 10px;
                font-weight: 700;
            }
            QLabel#subtitleSummaryBadge {
                background-color: #0a1818;
                color: #4ecdc4;
                border: 1px solid #1a3838;
                border-radius: 999px;
                padding: 2px 8px;
                font-size: 10px;
                font-weight: 700;
            }
            QLabel#ttsStatusBadge {
                background-color: #251500;
                color: #fbbf24;
                border: 1px solid #a06010;
                border-radius: 999px;
                padding: 2px 8px;
                font-size: 10px;
                font-weight: 700;
            }
            QLabel#statusChip {
                background-color: #0e1218;
                color: #9ab0c8;
                border: 1px solid #1c2838;
                border-radius: 999px;
                padding: 3px 8px;
                font-size: 10px;
                font-weight: 600;
            }
            QLabel#statusChip[state="ok"] {
                background-color: #0a1a12;
                color: #6ee7a0;
                border: 1px solid #1a4830;
            }
            QLabel#statusChip[state="running"] {
                background-color: #1e1800;
                color: #fbbf24;
                border: 1px solid #806010;
            }
            QLabel#statusChip[state="na"] {
                background-color: #0d1016;
                color: #6a7888;
                border: 1px solid #1a2030;
            }
            QLabel#statusChip[state="pending"] {
                background-color: #0e1218;
                color: #9ab0c8;
                border: 1px solid #1c2838;
            }
            QPushButton {
                background-color: #0d1016;
                color: #c0d0e0;
                border: 1px solid #181c28;
                border-radius: 8px;
                padding: 6px 12px;
                font-weight: 600;
                font-size: 11px;
            }
            QPushButton:hover {
                background-color: #111520;
                border-color: #2a3040;
            }
            QPushButton#mainActionBtn, QToolButton#mainActionBtn {
                background-color: #4ecdc4;
                color: #040608;
                border: none;
                border-radius: 8px;
                font-size: 12px;
                font-weight: 700;
                border-bottom: 2px solid #2a9090;
                padding: 6px 14px;
            }
            QPushButton#mainActionBtn:hover, QToolButton#mainActionBtn:hover {
                background-color: #60d8d0;
            }
            QToolButton#mainActionBtn::menu-indicator {
                image: none;
                width: 0px;
            }
            QPushButton#secondaryActionBtn {
                background-color: #0e1520;
                color: #c0d8e8;
                border: 1px solid #233040;
                font-size: 11px;
                font-weight: 600;
                padding: 6px 12px;
            }
            QPushButton#secondaryActionBtn:hover {
                background-color: #121c28;
                border-color: #334058;
            }
            QPushButton#secondaryActionBtn::menu-indicator {
                width: 0px;
                image: none;
            }
            QMenu#headerMoreMenu, QMenu#generateMenu, QMenu#generateStepMenu {
                background-color: #09090e;
                color: #c8d8e8;
                border: 1px solid #161828;
                padding: 4px;
            }
            QMenu#headerMoreMenu::item, QMenu#generateMenu::item, QMenu#generateStepMenu::item {
                background-color: transparent;
                color: #c8d8e8;
                padding: 6px 12px;
                border-radius: 6px;
            }
            QMenu#generateStepMenu::item:enabled {
                background-color: #0d1820;
                color: #d0e8f8;
                border: 1px solid #1e3848;
                font-weight: 700;
            }
            QMenu#generateStepMenu::item:disabled {
                background-color: #09090e;
                color: rgba(100, 120, 140, 110);
                border: 1px solid #101418;
                font-weight: 400;
            }
            QMenu#headerMoreMenu::item:selected, QMenu#generateMenu::item:selected, QMenu#generateStepMenu::item:selected {
                background-color: #0d1016;
                color: #e0f0ff;
            }
            QMenu#generateStepMenu::item:disabled:selected {
                background-color: #09090e;
                color: rgba(100, 120, 140, 110);
            }
            QMenu#headerMoreMenu::separator, QMenu#generateMenu::separator, QMenu#generateStepMenu::separator {
                height: 1px;
                background: #161828;
                margin: 4px 6px;
            }
            QPushButton#workflowTabBtn {
                background-color: #0a0b14;
                color: #6a7888;
                border: 1px solid #141620;
                border-radius: 6px;
                padding: 4px 8px;
                font-size: 10px;
                font-weight: 600;
            }
            QPushButton#workflowTabBtn:hover {
                background-color: #0d0e18;
                border-color: #202430;
            }
            QPushButton#workflowTabBtn:checked {
                background-color: #0d1818;
                color: #4ecdc4;
                border-color: #2a5050;
            }
            QStackedWidget#leftPanelStack {
                background: transparent;
            }
            QLineEdit, QTextEdit, QComboBox, QSpinBox, QDoubleSpinBox {
                background-color: #09090e;
                border: 1px solid #181c28;
                border-radius: 8px;
                color: #c8d8e8;
                padding: 6px;
            }
            QScrollArea#segmentEditorScroll {
                background-color: transparent;
                border: none;
            }
            QWidget#segmentEditorContainer {
                background-color: transparent;
            }
            QFrame#segmentInspectorCard {
                background-color: #09090e;
                border: 1px solid #161828;
                border-radius: 0px;
            }
            QTextEdit#segmentInspectorEditor {
                background-color: #0a0b14;
                border: 1px solid #1e2838;
                border-radius: 8px;
                padding: 8px 10px;
            }
            QTextEdit#segmentInspectorEditor:focus {
                border: 1px solid #2a5050;
                background-color: #0c0d18;
            }
            QLineEdit:focus, QTextEdit:focus, QComboBox:focus, QSpinBox:focus, QDoubleSpinBox:focus {
                border: 1px solid #4ecdc4;
            }
            QLineEdit:disabled, QTextEdit:disabled, QComboBox:disabled, QSpinBox:disabled, QDoubleSpinBox:disabled {
                background-color: #07080c;
                color: #3a4858;
                border: 1px solid #111420;
            }
            QLineEdit::placeholder, QTextEdit {
                selection-background-color: #1e3848;
            }
            QProgressBar {
                border: 1px solid #141620;
                border-radius: 6px;
                text-align: center;
                background-color: #09090e;
                color: #6a7888;
                font-size: 10px;
            }
            QProgressBar::chunk {
                background-color: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #4ecdc4, stop:1 #2a9090);
                border-radius: 6px;
            }
            QLabel {
                background: transparent;
                color: #9ab0c8;
                font-size: 11px;
            }
            QCheckBox {
                background: transparent;
                color: #9ab0c8;
            }
            QRadioButton {
                background: transparent;
                color: #9ab0c8;
            }
            QScrollArea {
                border: none;
                background-color: #09090e;
            }
            QScrollBar:vertical {
                border: none;
                background: #07080c;
                width: 8px;
                margin: 0px;
            }
            QScrollBar::handle:vertical {
                background: #1e2838;
                min-height: 20px;
                border-radius: 4px;
            }
            QScrollBar::handle:vertical:hover {
                background: #2a3848;
            }
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                height: 0px;
            }
            /* Fix ComboBox Dropdown colors */
            QComboBox QAbstractItemView {
                background-color: #09090e;
                color: #c8d8e8;
                selection-background-color: #1e3848;
                border: 1px solid #181c28;
                outline: none;
            }
            QMessageBox {
                background-color: #07080f;
            }
            QMessageBox QLabel {
                color: #c8d8e8;
                background: transparent;
            }
            QMessageBox QPushButton {
                min-width: 80px;
            }
            QTabWidget::pane {
                border: 1px solid #161828;
                border-radius: 8px;
                background: #09090e;
                top: -1px;
            }
            QTabBar::tab {
                background: #0a0b14;
                color: #6a7888;
                padding: 7px 12px;
                border: 1px solid #161828;
                border-bottom: none;
                border-top-left-radius: 7px;
                border-top-right-radius: 7px;
                min-width: 90px;
            }
            QTabBar::tab:selected {
                background: #09090e;
                color: #4ecdc4;
            }
            QSlider::groove:horizontal {
                border: none;
                height: 4px;
                background: #111420;
                border-radius: 2px;
            }
            QSlider::handle:horizontal {
                background: #4ecdc4;
                border: 2px solid #2a9090;
                width: 12px;
                height: 12px;
                margin: -4px 0;
                border-radius: 6px;
            }
            QSlider::handle:horizontal:hover {
                background: #60d8d0;
                border-color: #38a8a0;
            }
            QSlider::sub-page:horizontal {
                background: #4ecdc4;
                border-radius: 2px;
            }
            QSlider::add-page:horizontal {
                background: #111420;
                border-radius: 2px;
            }
            QSlider::groove:vertical {
                border: none;
                width: 4px;
                background: #111420;
                border-radius: 2px;
            }
            QSlider::handle:vertical {
                background: #4ecdc4;
                border: 2px solid #2a9090;
                width: 12px;
                height: 12px;
                margin: 0 -4px;
                border-radius: 6px;
            }
            QSlider::sub-page:vertical {
                background: #4ecdc4;
                border-radius: 2px;
            }
            QSlider::add-page:vertical {
                background: #111420;
                border-radius: 2px;
            }
        """
