import csv
import time
import requests
import json

INPUT_FILE = 'clients.csv'
OUTPUT_FILE = 'clients.json'
GEOCODE_URL = 'https://nominatim.openstreetmap.org/search'

headers = {
    'User-Agent': 'FinanceMapTool/1.0 (your_email@example.com)'
}

def geocode_address(address):
    params = {
        'q': address,
        'format': 'json',
        'limit': 1
    }
    response = requests.get(GEOCODE_URL, params=params, headers=headers)
    data = response.json()
    if data:
        return float(data[0]['lat']), float(data[0]['lon'])
    return None, None

def main():
    clients = []
    with open(INPUT_FILE, 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            name = row['Name']
            address = row['Address']
            investment = float(row['Investment'])
            lat, lon = geocode_address(address)
            if lat is not None:
                clients.append({
                    'name': name,
                    'address': address,
                    'investment': investment,
                    'lat': lat,
                    'lng': lon
                })
                print(f"Geocoded: {name} at ({lat}, {lon})")
            else:
                print(f"Failed to geocode: {name} at {address}")
            time.sleep(1)  # Be nice to the API

    with open(OUTPUT_FILE, 'w') as f:
        json.dump(clients, f, indent=2)

if __name__ == '__main__':
    main()
