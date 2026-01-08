import requests
import re
import random
import time

payload = {}
files={}
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/124.0.0.0 Safari/537.36"
}
pattern = r'<input[^>]*type=["\']submit["\'][^>]*value=["\']Continue["\'][^>]*>'
pattern2 = r'<h1>\s*Page Not Found\s*</h1>'

workingLinks = []


def genNumber():
    #I haven't tested out the exact range yet
    num = random.randint(10000,20000)
    return num

def validateURL(url):
    response = requests.request("GET",url,headers=headers)
    match = re.findall(pattern,response.text,re.IGNORECASE)
    match2 = re.findall(pattern2,response.text,re.IGNORECASE)
    if(len(match)==0 and len(match2)==0):
        return True
    else:
        return False
    
def main():
    while True:
        num = genNumber()
        url = "https://canvas.eee.uci.edu/eportfolios/"+str(num) 
        print("Trying URL",url)
        response = validateURL(url)
        if(response):
            print("Worked adding to list!")
            workingLinks.append(url)
        else:
            print("URL DID NOT WORK")
        if(len(workingLinks)>20):
            break
    print(workingLinks)
        
main()
    
