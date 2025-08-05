import csv
import requests
import xml.etree.ElementTree as ET
import time

INPUT_FILE = 'address_list.txt'
OUTPUT_FILE = 'address_list_with_coords.csv'
BASE_URL = 'https://geocode.csis.u-tokyo.ac.jp/cgi-bin/simple_geocode.cgi'

def geocode_address(address):
    try:
        response = requests.get(BASE_URL, params={'addr': address})
        response.encoding = 'utf-8'
        if response.status_code == 200:
            root = ET.fromstring(response.text)
            candidate = root.find('candidate')
            if candidate is not None:
                lon = candidate.find('longitude').text
                lat = candidate.find('latitude').text
                return lon, lat
    except Exception as e:
        print(f"エラー: {address} → {e}")
    return None, None

def main():
    with open(INPUT_FILE, 'r', encoding='utf-8') as infile, \
         open(OUTPUT_FILE, 'w', encoding='utf-8', newline='') as outfile:
        
        reader = csv.reader(infile)
        writer = csv.writer(outfile)
        writer.writerow(['住所', '経度(longitude)', '緯度(latitude)'])

        for row in reader:
            if not row:
                continue
            address = row[0].strip()
            print(f"処理中: {address}")
            lon, lat = geocode_address(address)
            writer.writerow([address, lon, lat])
            time.sleep(0.5)

    print(f"完了！結果は「{OUTPUT_FILE}」に保存しました")

if __name__ == '__main__':
    main()
