from PyQt5.QtWidgets import QWidget,QApplication,QMainWindow,QLabel,QLineEdit,QHBoxLayout,QVBoxLayout,QPushButton
from PyQt5.QtCore import QObject, Qt,QThread,pyqtSignal
from PyQt5.QtGui import QFont
from Weather_api import Weather
import time
import sys

class Worker(QObject):
    """
    Responsible for the connection between API and UI for constant listening
    """
    finished = pyqtSignal(object)

    def __init__(self,func):
        super().__init__()
        self.func = func
    def run(self):
        """emits the result from API"""
        result = self.func()
        self.finished.emit(result)

class Weather_Widget(QWidget):
    """
    Weather Widget class:
        Responsible for initialising the interface and functionality of widgets
    """
    def __init__(self):
        """Initializes the class"""
        super().__init__()
        self.initUI()
    def initUI(self):
        """Creates all the UI widgets and layouts"""
        self.submit = QPushButton("Submit")
        self.result = QLabel()
        self.description = QLabel()
        self.user_input = QLineEdit()
        self.emoji = QLabel()
        self.emoji_list = {"Clear": "☀️",
                    "Clouds": "☁️",
                    "Rain": "🌧️",
                    "Drizzle": "🌦️",
                    "Thunderstorm": "⛈️",
                    "Snow": "❄️",
                    "Mist": "🌫️",
                    "Fog": "🌫️",
                    "Haze": "🌫️",
                    "Smoke": "💨",
                    "Dust": "🌪️",
                    "Sand": "🌪️",
                    "Ash": "🌋",
                    "Squall": "💨",
                    "Tornado": "🌪️"
                    }
        vbox_H = QVBoxLayout()
        vbox = QVBoxLayout()
        hbox = QHBoxLayout()

        self.user_input.setPlaceholderText("Enter City:")
        self.user_input.setFixedWidth(150)
        hbox.addStretch()
        hbox.addWidget(self.user_input)
        hbox.addWidget(self.submit, alignment = Qt.AlignCenter)
        hbox.addStretch()

        vbox_H.addLayout(hbox)
        vbox_H.addSpacing(10)

        vbox.addStretch()
        vbox.addLayout(vbox_H)
        vbox.addWidget(self.description,alignment = Qt.AlignCenter)
        vbox.addWidget(self.result,alignment = Qt.AlignCenter)
        vbox.addWidget(self.emoji,alignment = Qt.AlignCenter)
        
        vbox.addStretch()
        self.setLayout(vbox)

        self.emoji.setObjectName("Emoji")
        self.description.setObjectName("Description")
        self.result.setObjectName("Temp")
        self.submit.setObjectName("Enter")
        self.user_input.setObjectName("Input")
        self.setStyleSheet("""
                                QLabel{
                                font-weight: bold;
                                }

                                #Emoji{
                                font-size: 30px;
                                }

                                #Description{
                                font-size: 15px;
                                }

                                #Temp{
                                font-size: 35px;
                                }

                                #Input{
                                border-radius: 3px;
                                font-weight: 400;
                                border-width: 1px;
                                border-color:black;
                                border-style: solid;
                                height:20px;
                                }

                                #Enter{
                                border-radius: 2px;
                                background-color: rgb(136,139,138);
                                color: white;
                                font-weight:700;
                                font-size: 12px;
                                padding:4px;
                                }
                                #Enter:hover{
                                backgroud-color:rgb (108,111,110)}
                                
        """)
        self.emoji.setFont(QFont("Segoe UI Emoji"))

        self.submit.clicked.connect(self.connector)
        self.user_input.returnPressed.connect(self.connector)

    def update_ui(self,data):
        """Receives the data emitted from "Worker" and updates the specific variables using it"""
        emoji_text,description_val,result_val = data
        
        self.emoji.setText(self.emoji_list.get(emoji_text))
        self.description.setText(description_val.capitalize())
        if result_val:
            self.result.setText(f"{result_val} C")

    def connector(self):
        """Sets the Worker class and sends input to API"""
        city = self.user_input.text()
        weather = Weather()
        self.description.setText("Loading..")
        self.result.setText("")
        self.emoji.setText("⏳")
        
        self.thread = QThread()
        self.worker = Worker(lambda:weather.fetch(city))
        self.worker.moveToThread(self.thread)
        self.thread.started.connect(self.worker.run)
        self.worker.finished.connect(self.update_ui)
        self.worker.finished.connect(self.thread.quit)
        self.worker.finished.connect(self.worker.deleteLater)
        self.thread.finished.connect(self.thread.deleteLater)
        self.thread.start()
        