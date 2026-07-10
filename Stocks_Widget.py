from PyQt5.QtWidgets import QAbstractScrollArea,QSizePolicy,QLineEdit,QWidget,QApplication,QMainWindow,QLabel,QHBoxLayout,QVBoxLayout,QTableView
from PyQt5.QtCore import Qt,QThread,QAbstractTableModel,QTimer,QModelIndex
from Stocks_api import Stock
from PyQt5.QtGui import QColor
import sys 
import time
class TableModel(QAbstractTableModel):
    """Class handling table methods and functions"""
    def __init__(self):
        """Initialises the table"""
        super().__init__()
        self.Row_stock = [] #Row Handling
        self._data = {} #Data storage
        self._column = ["Price","Volume","Profit"] #Column Handling 

    def headerData(self, section, orientation, role): #Header names
        """Sets the name for rows and columns respectively"""
        if role == Qt.DisplayRole:
            if orientation == Qt.Vertical:
                return self.Row_stock[section]
            elif orientation == Qt.Horizontal:
                return self._column[section]
            
    def data(self,index,role): #updates values onto the table
        """Updates the column values for each row specifically"""
        if role == Qt.DisplayRole:
            return self._data.get(self.Row_stock[index.row()])[index.column()]
        if role == Qt.ForegroundRole:
            if index.column() == 2:
                val = self._data.get(self.Row_stock[index.row()])[index.column()]
                if val > 0:
                    return QColor("green")
                elif val < 0:
                    return QColor("red")
                else:
                    return QColor("grey")


        
    def rowCount(self,index):
        """Returns the number of Rows"""
        return len(self._data)
    
    def columnCount(self,index):
        """Returns the number of column"""
        return 3  
    
    def update_data(self,stock,data): #Updates the data and Row name if necessary
        """Appends the new stocks and their data into the stores"""
        if stock not in self._data.keys():
            self.Row_stock.append(stock)
        self._data[stock] = data

        
    def removeRow(self, row, parent = QModelIndex):
        """Carries out the deletion of any rows from the table as per User input"""
        if row < 0 or row > len(self._data):
            return False
        
        self.beginRemoveRows(QModelIndex(),row,row)
        stock = self.Row_stock.pop(row)

        del self._data[stock]
        self.endRemoveRows()

#Issues - Sizing after deletion
class Stock_Widget(QWidget):
    """Class responsible for the layout and functioning of the Stock_Widget"""
    def __init__(self):
        """Initialises the class"""
        super().__init__()
        self.table = QTableView()
        self.model = TableModel()
        self.status = QLabel("")
        self.search = QLineEdit()
        

        #self.stock = [BINANCE:XRPUSDT,BINANCE:BTCUSDT,BINANCE:ETHUSDT,"BINANCE:SOLUSDT","BINANCE:DOGEUSDT","BINANCE:BNBUSDT","BINANCE:ADAUSDT","BINANCE:AVAXUSDT","BINANCE:LINKUSDT","BINANCE:SUIUSDT"]

        self.table.setModel(self.model)
        self.init_UI()
        self.init_api()

        self.search.setPlaceholderText("Enter symbol : (BINANCE:XRPUSDT)")
        self.table.doubleClicked.connect(self.deletion_pro)
        self.search.returnPressed.connect(self.connector)
    def init_UI(self):
        """Sets up the widgets, layouts and their contents respectively"""
        self.vbox = QVBoxLayout()
        self.vbox.addWidget(self.search)
        self.vbox.addWidget(self.status)
        self.vbox.addWidget(self.table,alignment = Qt.AlignTop)
        

        self.search.setMaximumWidth(302)
        self.search.setMinimumWidth(100)
        
        self.table.setSizeAdjustPolicy(QAbstractScrollArea.AdjustToContents)
        self.table.setSizePolicy(QSizePolicy.Expanding,QSizePolicy.Minimum)
        self.table.setMaximumHeight(200)
        self.table.setMinimumWidth(302)
        self.table.setMaximumWidth(500)

        self.vbox.addStretch()
        self.setLayout(self.vbox)
        self.adjustSize()

    def deletion_pro(self,index):
        """Handles the appropriate calls during deletion"""
        index = self.table.currentIndex()
        self.worker.unsubscribe(self.model.Row_stock[index.row()])
        self.model.removeRow(index.row())

    def init_api(self):
            """Sets up Threading for constant listening of stock data from API side"""
            self.worker= Stock()
            self.thread = QThread()
            self.worker.moveToThread(self.thread)
            self.thread.started.connect(self.worker.run)
            self.worker.data_recieved.connect(self.update_table)
            self.worker.invalid.connect(self.invalid)
            self.thread.start()
     
    def connector(self):
        """Sets up the appropriate calls to append the stock onto the table"""
        stock = self.search.text().strip()
        self.search.clear()
        self.search.setFocus()
        
        if stock not in self.model.Row_stock:
            self.status.setText("Loading...")
            self.worker.last_sig_sent[stock] = [time.time(),None]
            self.worker.subscribe(stock)

    def invalid(self,stock,condition):
        """Informs the User regarding an Invalid input/stock"""
        self.status.setText(f"{stock} has encountered an error: '{condition}'")
        QTimer.singleShot(3000,self.status_handler)

    def status_handler(self):
        """Responsible to determine the visibility of 'loading'"""
        if self.worker.stack:
            self.status.setText("Loading..")
        else:
            self.status.clear()

    def update_table(self,stock,data):
        """Responsible for the appropriate calls to update the contents of the table"""
        if stock in self.worker.stack.keys():
            del self.worker.stack[stock]
            self.status_handler()
           
        if stock in self.model.Row_stock:
            self.model.update_data(stock,data) 
            row = self.model.Row_stock.index(stock)
            col_1 = self.model.index(row,0)
            col_2 = self.model.index(row,1)
            self.model.dataChanged.emit(col_1,col_2)
        else:
            self.model.update_data(stock,data) 
            self.model.layoutChanged.emit()
