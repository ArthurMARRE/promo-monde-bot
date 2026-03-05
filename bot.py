import requests
from bs4 import BeautifulSoup

# REMPLACE PAR TON LIEN DISCORD (facultatif mais recommandé)
DISCORD_WEBHOOK_URL = "" 

def send_alert(message):
    if DISCORD_WEBHOOK_URL:
        requests.post(DISCORD_WEBHOOK_URL, json={"content": message})
    print(message)

def check_dealabs():
    headers = {'User-Agent': 'Mozilla/5.0'}
    url = "https://www.dealabs.com/search?q=le+monde&sort=new"
    
    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, 'html.parser')
    deals = soup.find_all('article')

    for deal in deals:
        title_tag = deal.find('a', class_='cept-tt')
        if title_tag:
            title = title_tag.get_text().lower()
            if "monde" in title and ("veepee" in title or "1€" in title):
                link = title_tag['href']
                send_alert(f"🚨 PROMO TROUVÉE : {title} \n 🔗 {link}")
                return

    print("Rien trouvé pour le moment.")

if __name__ == "__main__":
    check_dealabs()
