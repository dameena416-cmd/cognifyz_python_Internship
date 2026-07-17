import requests
from bs4 import BeautifulSoup
import csv
url = "https://quotes.toscrape.com/"
response = requests.get(url)
if response.status_code == 200:
  soup = BeautifulSoup(response.text,"html.parser")
  quotes=soup.find_all("span",class_="text")
  with open("quotes_dataset.csv","w",newline="",encoding="utf-8") as file:
     writer = csv.writer(file)
     writer.writerow(["quote"])
     for quote in quotes:
        writer.writerow(["quote.text"])
print("data collected successfully!")
print("dataset saved as quotes_dataset.csv")


