from Error_codes import Errors
import requests
from dotenv import load_dotenv
import os
class Weather:
    """API weather class: Responsible for sending API calls and returning it"""
    def __init__(self):
        load_dotenv()
        self.api = os.getenv("OPENWEATHER_API_KEY")
    def fetch(self,city):
        self.url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={self.api}"
        try:
            response = requests.get(self.url, timeout = 5)
            response.raise_for_status()
            data = response.json()
            if data.get("cod") == 200:
                return (data["weather"][0]["main"],
                        data["weather"][0]["description"],
                        f"{data["main"]["temp"]-273.15:.0f}",
                        )
            else:
                return (None,f"{Errors.get(data["cod"])}",None)
        except requests.exceptions.HTTPError as http_error:
            return (None,f"HTTP error: {http_error.response.status_code}",None)
        except requests.exceptions.ConnectionError:
            return (None,"Connection Error- \n Check your Internet Connection",None)
        except requests.exceptions.Timeout:
            return (None,"Request Timeout- \nthe server did not receive a complete request from the client within the server’s allotted timeout period",None)
        except requests.exceptions.TooManyRedirects:
            return (None,"Too Many Redirects- \nCheck your URL",None)
        except requests.exceptions.RequestException as req_error:
            return (None,f"Request Error- \n{req_error}",None)
