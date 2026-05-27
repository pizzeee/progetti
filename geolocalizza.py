import requests
import socket

def scopri_pos_server(url):
    try:
        
        ip_server = socket.gethostbyname(url)
        print(f"\nAnalyzed site: {url}")
        print(f"Server IP: {ip_server}")
        
        risposta = requests.get(f"https://ipapi.co/{ip_server}/json/").json()
        
        citta = risposta.get("city", "Sconosciuta")
        regione = risposta.get("region", "Sconosciuta")
        nazione = risposta.get("country_name", "Sconosciuta")
        azienda = risposta.get("org", "Sconosciuto")
        
        print(f"Position: {citta}, {regione} ({nazione})")
        print(f"Organization: {azienda}\n")
        
    except Exception as error:
        print(f"Something went wrong: {error}")

scopri_pos_server("wikipedia.org")
scopri_pos_server("baidu.com")