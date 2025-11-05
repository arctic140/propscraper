# scraper-python.py
# To run this script, paste `python scraper.py` in the terminal

# import requests
# from bs4 import BeautifulSoup


# def scrape():
    
#     url = 'https://www.rightmove.co.uk/properties/87279609#/?channel=RES_BUY'
#     response = requests.get(url)
#     soup = BeautifulSoup(response.text, 'html.parser')
#     print(soup)



# if __name__ == '__main__':
#     scrape()

###

# import requests
# from bs4 import BeautifulSoup

# def scrape_rightmove_listing(url):
#     headers = {
#         'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
#     }
    
#     response = requests.get(url, headers=headers)
#     soup = BeautifulSoup(response.content, 'html.parser')
    
#     # Example selectors (these may change)
#     price = soup.find('div', class_='_1gfnqJ3Vtd1z40MlC0MzXu').text
#     address = soup.find('h1', itemprop='streetAddress').text
#     bedrooms = soup.find('div', class_='bedroom-info').text
    
#     return {
#         'price': price,
#         'address': address,
#         'bedrooms': bedrooms
#     }

# scrape_rightmove_listing('https://www.rightmove.co.uk/properties/87279609#/?channel=RES_BUY')

import requests
from bs4 import BeautifulSoup

url = "https://www.rightmove.co.uk/properties/87279609#/?channel=RES_BUY"
# headers = {
#     'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
# }

# response = requests.get(url, headers=headers)
# print(response.status_code)  # Should be 200
# print(response.text[:2000])  # Print first 2000 characters to see what you got

def scrape_rightmove_listing(url):
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    }
    
    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.content, 'html.parser')
    
    # Safe extraction with error handling
    data = {}
    
    price_elem = soup.find('div', class_='_1gfnqJ3Vtd1z40MlC0MzXu')
    data['price'] = price_elem.text.strip() if price_elem else None
    
    address_elem = soup.find('h1', itemprop='streetAddress')
    data['address'] = address_elem.text.strip() if address_elem else None
    
    # Or use .get_text() with a default
    bedrooms_elem = soup.find('div', class_='p._1hV1kqpVceE9m-QrX_hWDN')
    data['bedrooms'] = bedrooms_elem.get_text(strip=True) if bedrooms_elem else 'Not found'

    sqft_elem = soup.find('span', {"p": "_1hV1kqpVceE9m-QrX_hWDN  "})
    data['sqft'] = sqft_elem.get_text(strip=True) if sqft_elem else 'Not found'
    return data

print(scrape_rightmove_listing(url))