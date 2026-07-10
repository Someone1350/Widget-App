from PyQt5.QtWidgets import QWidget,QApplication,QMainWindow,QScrollArea,QLabel,QLineEdit,QVBoxLayout,QWidget,QPushButton,QHBoxLayout
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QPixmap
from datetime import datetime
import requests
import sys
from News import News
class News_Widget(QWidget):
    """Class for News UI and functionality"""
    def __init__(self):
        """Initialises the Class News_Widget"""
        super().__init__()
        self.n = News()
        self.page = 0
        self.last_q = ""
        
        self.button = {}
        self.image_label = {}
        self.text_label = {}
        self.init_UI()

    def news_updt(self,page=1,content=""):
        """Updates the news contents for new and existing contents"""
        if not content:
            self.content = self.search.text()
        else:
            self.content = content

        self.last_q = self.content
        self.search.clear()
        self.search.setFocus()

        self.res,id = self.n.run(self.content,page)
        widget= QWidget()
        D_vbox = QVBoxLayout()

        if "errors" in self.res:
            error = QLabel(f"{self.res["errors"]}")
            D_vbox.addWidget(error)
        elif self.res and id:
            self.page = page
  
            hbox = {}

            for i in id:
                self.button[i] = QPushButton("Show more")
                self.text_label[i] = QLabel(self.res[i]["title"])
                self.image_label[i] = QLabel()
                hbox[i] = QHBoxLayout()

                hbox.get(i).addWidget(self.image_label[i])
                hbox.get(i).addWidget(self.text_label[i])
                hbox.get(i).addWidget(self.button[i],alignment = Qt.AlignTop)
                hbox[i].addStretch()
                D_vbox.addLayout(hbox[i]) 

                self.text_label[i].setWordWrap(True)
                self.button[i].setFixedWidth(100)
                self.button[i].setProperty("id",i)
                self.button[i].clicked.connect(self.content_show)
            
            
        widget.setLayout(D_vbox)

        self.scroll.setWidget(widget)
        self.scroll.setWidgetResizable(True)

    def init_UI(self):
        """Adds the UI widgets and layouts for visibility"""
        self.scroll = QScrollArea()
        self.search = QLineEdit()
        self.description = QLabel()
        self.left = QPushButton("<")
        self.right = QPushButton(">")
        vbox = QVBoxLayout()
        hbox = QHBoxLayout()
        
        hbox.addWidget(self.left)
        hbox.addWidget(self.right)
        vbox.addWidget(self.search)
        vbox.addWidget(self.description)
        vbox.addWidget(self.scroll)
        vbox.addLayout(hbox)

        
        self.setLayout(vbox)

        self.left.clicked.connect(lambda: self.pagination("Left"))
        self.right.clicked.connect(lambda: self.pagination("Right"))
        self.search.returnPressed.connect(self.news_updt)            
            
    def content_show(self,id):
        """Sets up contents cleanly when 'Show more' is clicked"""
        button = self.sender()
        id = button.property("id")

        if self.button[id].text() == "Show more":
            img_response = requests.get(self.res[id]["image"])
            pixmap = QPixmap()
            
            if img_response:
                pixmap.loadFromData(img_response.content)
                self.image_label[id].setPixmap(pixmap.scaledToWidth(150,Qt.SmoothTransformation))
            self.text_label[id].setOpenExternalLinks(True)
            self.text_label[id].setTextFormat(Qt.RichText)
            dt = datetime.strptime(self.res[id]['publishedAt'],"%Y-%m-%dT%H:%M:%SZ")
            self.text_label[id].setText(
                    f"{self.res[id]['title']}<br><br>"
                    f"{self.res[id]['content']}<br><br>"
                    f"Published at: {dt.strftime("%d %b %Y, %H:%M UTC")}<br>"
                    f"Language: {self.res[id]['lang']}<br>"
                    f"Country: {self.res[id]['country']}<br>"
                    f'SOURCE: <a href="{self.res[id]["source"]}">'
                    f'{self.res[id]["source_name"]}</a>'
)         
           
            self.button[id].setText("Show less")
        else:
            self.image_label[id].clear()
            self.text_label[id].setText(self.res[id]["title"])
            self.button[id].setText("Show more")
    
    def pagination(self,direction):
        """Calls appropriate functions when user requests for a different page"""
        if not self.content:
            return 
        if direction == "Left":
            if self.page > 1:
                self.news_updt(page = self.page-1, content = self.last_q)
        else:
            self.news_updt(page = self.page+1 , content = self.last_q)
