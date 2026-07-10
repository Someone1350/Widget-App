
import json
import requests
from dotenv import load_dotenv
import os


class News:
    """Class for calling API requests regarding News"""
    def __init__(self):
        """Initialses the class"""
        load_dotenv()
        self._apikey = os.getenv("GNEWS_API_KEY")
    def run(self,example,page):
        """Function based on requesting and modifying the news data"""
        self.url = f"https://gnews.io/api/v4/search?q={example}&lang=en&apikey={self._apikey}&page={page}"        
        response = requests.get(self.url)
        data = response.json()
        res = {}
        id_list = []
        if "articles" in data.keys():
            for item in data["articles"]:
                id = item.get("id")  
                title = item.get("title")
                description = item.get("description")
                content = item.get("content")
                image = item.get("image")
                publishedAt = item.get("publishedAt")
                lang = item.get("lang")
                source = item["source"].get("url")
                source_name = item["source"].get("name")
                country = item["source"].get("country")
                id_list.append(id)
                res[id] = {"title":title,
                        "description":description,
                        "content":content,
                        "image":image,
                        "publishedAt":publishedAt,
                        "lang":lang,
                        "source":source,
                        "source_name":source_name,
                        "country":country}
                
        elif "errors" in data.keys():
            res["errors"] = data.get("errors")

        return res,id_list