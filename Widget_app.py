from PyQt5.QtWidgets import QWidget,QMainWindow,QApplication,QStackedWidget,QHBoxLayout
import Stocks_Widget
import News_Widget
import Weather_Widget
import sys
import inspect

class widget(QMainWindow):
    def __init__(self):
        stack = QStackedWidget()
        super().__init__()
        self.setCentralWidget(stack)
        weather = Weather_Widget.Weather_Widget()
        stock = Stocks_Widget.Stock_Widget()
        news = News_Widget.News_Widget()
        hbox = QHBoxLayout()
        widget = QWidget()
        hbox.addWidget(weather)
        hbox.addWidget(stock)
        hbox.addWidget(news)
        widget.setLayout(hbox)
        stack.addWidget(widget)
        print(inspect.getdoc(stock))

        
        
app = QApplication(sys.argv)
window = widget()
window.show()
sys.exit(app.exec_())