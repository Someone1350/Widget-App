#,"BINANCE:BTCUSDT","BINANCE:ETHUSDT","BINANCE:SOLUSDT","BINANCE:DOGEUSDT","BINANCE:BNBUSDT","BINANCE:ADAUSDT","BINANCE:AVAXUSDT","BINANCE:LINKUSDT","BINANCE:SUIUSDT"
import websocket
import finnhub 
from PyQt5.QtCore import QObject,pyqtSignal
import json
import time
import threading
from dotenv import load_dotenv
import os


class Stock(QObject):
    """API class to retrieve and process data"""
    data_recieved = pyqtSignal(str,list) #Signal to emit data
    invalid = pyqtSignal(str,str)

    def __init__(self):
        """Initialises variables"""
        super().__init__()
        load_dotenv()
        self._api = os.getenv("FINNHUB_API_KEY")
        self.last_sig_sent = {} #Has time passed after the last signal sent of all symbols
        self.stack = {}
        self.client = finnhub.Client(api_key=self._api)
    def run(self):
        """Parent function for handling websocket functions"""
        def on_message(ws, message):
            """Receives data from API call"""
            data = json.loads(message)
            store = []
            for key,value in data["data"][0].items():
                if key == "s":
                    symbol = value
                elif key != "t": #Modifies the unreadable data from api into readable format
                    store.append(value)

            if self.last_sig_sent[symbol][1] is None:
                self.last_sig_sent[symbol][1] = store[0]
            
            if time.time() - self.last_sig_sent[symbol][0] >= 2:#Determines when to sent the signal
                store.append(round(store[0]-self.last_sig_sent[symbol][1],2)) 
                self.last_sig_sent[symbol][0] = time.time()
                self.data_recieved.emit(symbol,store)
                
                
        def on_error(ws, error):
            pass

        def on_close(ws, close_status_code, close_msg):
            pass

        def on_open(ws):
            """Calls subscription for any pairs initially - Modified for use with logging"""
            for key,value in self.last_sig_sent.items():
                ws.send(f'{{"type":"subscribe","symbol":"{key}"}}')


        websocket.enableTrace(False)

        self.ws = websocket.WebSocketApp(
            f"wss://ws.finnhub.io?token={self._api}",
            on_message= on_message,
            on_error= on_error,
            on_close= on_close
        )
        
        self.ws.on_open = on_open

        threading.Thread(target = self.validation,daemon = True).start()
        self.ws.run_forever()

    def validation(self):
        """Checks for invalid pairs after a certain amount of time interval"""
        while True:
            time.sleep(1)
            if self.stack:
                temp = []
                for stock,times in list(self.stack.items()):
                    if time.time() - times > 20:
                        condition = "Timeout error"
                    elif time.time() - times > 5:
                        condition = self.lookup(stock)
                        if condition is True:
                            continue
                    else:
                        continue

                    temp.append([stock,False])
                    if len(stock) > 25:
                        stock = stock[:26] + "..."
                    self.invalid.emit(stock,condition)
                    
         
                length = len(temp)
                for _ in range(length):
                    stock,condition = temp.pop()
                    if not condition:
                        del self.last_sig_sent[stock]
                    del self.stack[stock]
    def subscribe(self,stock):
        """Subscribes stocks to receive their live data"""
        self.ws.send(f'{{"type":"subscribe","symbol":"{stock}"}}')
        self.stack[stock] = time.time()
        
    def unsubscribe(self,stock):
        """Unsubscribes pair's data from being receieved any further"""
        self.ws.send(f'{{"type":"unsubscribe","symbol":"{stock}"}}')
        del self.last_sig_sent[stock]
    
    def lookup(self,stock):
        """Checks if the stock is present in the list"""
        if ":" not in stock:
            return "Invalid stock"
        else:
            split = stock.index(":")
            company = stock[:split]
        
        if company in self.client.crypto_exchanges():
            lookup = self.client.crypto_symbols(company)
            for x in lookup:
                if x['symbol'] == stock:
                    return True
            return "Invalid Pair"
        elif company.lower() in self.client.forex_exchanges():
            lookup = self.client.forex_symbols(company)
            for x in lookup:
                if x['symbol'] == stock:
                    return True
            return "Invalid Pair"
        else:
            return "Invalid company"