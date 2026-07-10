A desktop dashboard application built with **Python and PyQt5** . It is multi-functional with its ability to retrieve news, stock updates and weather in a single window
The application combines:

*  Weather information using **OpenWeather API**
*  Live stock market data using **Finnhub WebSocket API**
*  News headlines through API integration

This project wholly based on functinality and hence interface focus is minimal and basic. This project is free to use and can be also contributed.

---

## Features

### Weather Widget

* Retrieves current weather data from OpenWeather API
* Displays:
  * Temperature
  * Weather conditions
  * Location information

### Stock Market Widget

* Real-time stock price updates using Finnhub WebSocket API
* Dynamic stock subscription system
* Add and remove stock symbols while the application is running

Features:

* Current price tracking
* Volume updates
* Profit/loss calculations

### News Widget

* Fetches latest news headlines
* Displays article information in a dedicated widget
* Made compact allowing spaces for detailed contents only when needed
 
---

### APIs

* OpenWeather API (REST)
* Finnhub API (WebSocket)
* News API

---

## 📂 Project Structure

```
Widget/
│
├── Widget_app.py          # Main application entry point
│
├── Weather_Widget.py      # Weather UI component
├── Weather_api.py         # OpenWeather API handling
│
├── Stocks_Widget.py       # Stock dashboard UI
├── Stocks_api.py          # Finnhub WebSocket integration
│
├── News_Widget.py         # News UI component
├── News.py                # News API handling
│
├── Error_codes.py         # Error handling utilities
│
├── .gitignore
└── README.md
```

---

## 🔑 API Setup

This project requires API keys.

Create a `.env` file in the project directory(Can rename the example file to '.env' and insert the specific keys onto their respective variables):

```
OPENWEATHER_API_KEY=your_key_here
FINNHUB_API_KEY=your_key_here
NEWS_API_KEY=your_key_here
```

The `.env` file is excluded from GitHub to prevent exposing private API keys.

---

## Screenshots
<img width="1642" height="1001" alt="Stock drawio (1)" src="https://github.com/user-attachments/assets/ec978a6c-5a45-4e8c-813a-657a293a3fbf" />
<img width="832" height="989" alt="Untitled Diagram drawio" src="https://github.com/user-attachments/assets/fbdf355e-9c86-4c1a-8ff5-255865e0bb45" />
Above attached flow charts are for weather class and stocks respectively due to their relatively complex process (Especially stocks every code has its meaning I suggest to change the code to see what it does)

---

## Future Improvements

There is planned updates to be made in this project. But the project is free to use and thoroughly checked for optimisation and compactness while also keeping it clean and reusable for more features. 
---
## Journey

This project took 2 months of hardwork, Around 90% of code is written by me while the other was used by AI because most of the areas were new and it was my first complex project. Each day I started from small and ended up big tackling through every single edge case and fixing every single unnoticable bugs that provide maximum functionality advantage despite my limits on knowledge. There is a huge chunk of code where I have written manually when I completely lost track of the codes originality when I completely relied on AI and took harsh measures to make myself learn everything from scratch even if it took long to make this. I have gained a lot of new skills and resilence to tackle through these new problems I am encountering every single project. 

