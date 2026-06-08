import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QTextEdit,
    QPushButton,
    QComboBox,
    QGroupBox,
    QListWidget
)

from PySide6.QtCore import Qt
from workers.mic_worker import MicWorker
from workers.system_worker import SystemWorker
from audio.device_manager import DeviceManager
class MainWindow(QWidget):

    def __init__(self):
        super().__init__()
        self.worker = None
        self.system_worker = None
        self.setWindowTitle("Traductor en Tiempo Real")
        self.resize(1200, 800)

        self.setup_ui()

    def setup_ui(self):
        

        main_layout = QVBoxLayout(self)

        # ==================================================
        # Idioma destino
        # ==================================================

        #----

        languages_layout = QHBoxLayout()

        # =====================================
        # MICRÓFONO
        # =====================================

        mic_label = QLabel(
            "Idioma destino Mic:"
        )

        self.mic_language_combo = QComboBox()

        self.mic_language_combo.addItems([
            "es",
            "en",
            "fr",
            "de",
            "it",
            "pt",
            "ja",
            "ko",
            "zh-CN"
        ])

        # =====================================
        # AUDIO SISTEMA
        # =====================================

        system_label = QLabel(
            "Idioma destino Sistema:"
        )

        self.system_language_combo = (
            QComboBox()
        )

        self.system_language_combo.addItems([
            "es",
            "en",
            "fr",
            "de",
            "it",
            "pt",
            "ja",
            "ko",
            "zh-CN"
        ])

        # valores iniciales

        self.mic_language_combo.setCurrentText(
            "en"
        )

        self.system_language_combo.setCurrentText(
            "es"
        )

        languages_layout.addWidget(
            mic_label
        )

        languages_layout.addWidget(
            self.mic_language_combo
        )

        languages_layout.addSpacing(30)

        languages_layout.addWidget(
            system_label
        )

        languages_layout.addWidget(
            self.system_language_combo
        )

        languages_layout.addStretch()

        main_layout.addLayout(
            languages_layout
        )

        #----

        # ==================================================
        # MICRÓFONO
        # ==================================================

        mic_group = QGroupBox("Micrófono")

        mic_layout = QVBoxLayout()

        mic_layout.addWidget(QLabel("Texto Detectado"))

        self.mic_original_text = QTextEdit()
        self.mic_original_text.setReadOnly(True)

        mic_layout.addWidget(self.mic_original_text)

        mic_layout.addWidget(QLabel("Traducción"))

        self.mic_translated_text = QTextEdit()
        self.mic_translated_text.setReadOnly(True)

        mic_layout.addWidget(self.mic_translated_text)

        mic_group.setLayout(mic_layout)

        main_layout.addWidget(mic_group)

        # ==================================================
        # AUDIO DEL SISTEMA
        # ==================================================

        system_group = QGroupBox("Audio del Sistema")

        system_layout = QVBoxLayout()

        system_layout.addWidget(QLabel("Texto Detectado"))

        self.system_original_text = QTextEdit()
        self.system_original_text.setReadOnly(True)

        system_layout.addWidget(self.system_original_text)

        system_layout.addWidget(QLabel("Traducción"))

        self.system_translated_text = QTextEdit()
        self.system_translated_text.setReadOnly(True)

        system_layout.addWidget(self.system_translated_text)

        system_group.setLayout(system_layout)

        main_layout.addWidget(system_group)

        # ==================================================
        # HISTORIAL
        # ==================================================

        history_group = QGroupBox("Historial")

        history_layout = QVBoxLayout()

        self.history_list = QListWidget()

        history_layout.addWidget(self.history_list)

        history_group.setLayout(history_layout)

        main_layout.addWidget(history_group)

        # ==================================================
        # BOTONES
        # ==================================================

        buttons_layout = QHBoxLayout()

        self.start_mic_btn = QPushButton("Iniciar Micrófono")
        self.stop_mic_btn = QPushButton("Detener Micrófono")

        self.start_system_btn = QPushButton("Iniciar Audio Sistema")
        self.stop_system_btn = QPushButton("Detener Audio Sistema")
        
        self.start_mic_btn.clicked.connect(
            self.start_microphone
        )

        self.stop_mic_btn.clicked.connect(
            self.stop_microphone
        )

        self.start_system_btn.clicked.connect(
            self.start_system_audio
        )

        self.stop_system_btn.clicked.connect(
            self.stop_system_audio
        )

        buttons_layout.addWidget(self.start_mic_btn)
        buttons_layout.addWidget(self.stop_mic_btn)

        buttons_layout.addSpacing(30)

        buttons_layout.addWidget(self.start_system_btn)
        buttons_layout.addWidget(self.stop_system_btn)

        main_layout.addLayout(buttons_layout)

        devices_layout = QHBoxLayout()

        # ==========================
        # MICRÓFONO
        # ==========================

        mic_device_label = QLabel(
            "Micrófono:"
        )

        self.mic_device_combo = QComboBox()

        self.mic_device_combo.addItems(
            DeviceManager.get_microphones()
        )

        # ==========================
        # LOOPBACK
        # ==========================

        system_device_label = QLabel(
            "Audio Sistema:"
        )

        self.system_device_combo = (
            QComboBox()
        )

        self.system_device_combo.addItems(
            DeviceManager.get_loopbacks()
        )

        devices_layout.addWidget(
            mic_device_label
        )

        devices_layout.addWidget(
            self.mic_device_combo
        )

        devices_layout.addSpacing(30)

        devices_layout.addWidget(
            system_device_label
        )

        devices_layout.addWidget(
            self.system_device_combo
        )

        main_layout.addLayout(
            devices_layout
        )

        # ==================================================
        # ESTADO
        # ==================================================

        self.status_label = QLabel("Estado: Esperando inicio")
        self.status_label.setAlignment(Qt.AlignCenter)

        main_layout.addWidget(self.status_label)

    def add_history(self, text):
        self.history_list.addItem(text)

    def set_status(self, text):
        self.status_label.setText(text)

    def start_microphone(self):
        device_name = (
            self.mic_device_combo.currentText()
        )
        language = (
            self.mic_language_combo.currentText()
        )

        self.worker = MicWorker(
            target_language=language,
            device_name=device_name
        )

        self.worker.original_text_signal.connect(
            self.mic_original_text.setPlainText
        )

        self.worker.translated_text_signal.connect(
            self.mic_translated_text.setPlainText
        )

        self.worker.history_signal.connect(
            self.add_history
        )

        self.worker.status_signal.connect(
            self.set_status
        )

        self.worker.start()

    def stop_microphone(self):

        
        if self.worker:

            self.worker.stop()

    def start_system_audio(self):

        language = (
                self.system_language_combo.currentText()
        )
        device_name = (
            self.system_device_combo.currentText()
        )
        self.system_worker = (
            SystemWorker(
                target_language=language,
                device_name=device_name
            )
        )

        self.system_worker.original_text_signal.connect(
            self.system_original_text.setPlainText
        )

        self.system_worker.translated_text_signal.connect(
            self.system_translated_text.setPlainText
        )

        self.system_worker.history_signal.connect(
            self.add_history
        )

        self.system_worker.status_signal.connect(
            self.set_status
        )

        self.system_worker.start()


    def stop_system_audio(self):

        if self.system_worker:

            self.system_worker.stop()