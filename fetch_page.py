import sys
import requests
from bs4 import BeautifulSoup
import re

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/115.0 Safari/537.36"
}


def get_page_details(url):
    try:
        
        page = requests.get(url,  headers=HEADERS)
        page.raise_for_status()

        html = page.content.decode('utf-8')

        
        soup = BeautifulSoup(page.text, "html.parser")

        
        if soup.title:
        
            print("\nTitle of the page:")
            
            print(soup.title.get_text().strip())
        else:
            print("No title found")

      
        if soup.body:
            body_text = soup.body.get_text("\n", strip=True)
            print("\n")
            print("\nBody content of the page:")
            
            print(body_text) 
        else:
            print("No body content found")
        
        print("\n")

        print("\nAll hyperlinks on the page:")
        count=0
        
        for tag in soup.find_all("a"):
            link = tag.get("href")

            if link:
                print(link)
                count += 1

            if count == 100: 
                break

    except requests.exceptions.RequestException:
        print("Unable to fetch the webpage. Please check the URL.")

if __name__ == "__main__":

    if len(sys.argv) < 2:
        print("Please provide a URL")

    else:
        input_url = sys.argv[1]
        get_page_details(input_url)
    



