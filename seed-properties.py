import json, urllib.request

BASE = "http://127.0.0.1:8000/api"

def post(path, data, token=None):
    req = urllib.request.Request(BASE + path, data=json.dumps(data).encode(),
                                 headers={"Content-Type": "application/json", "Accept": "application/json",
                                          **({"Authorization": f"Bearer {token}"} if token else {})},
                                 method="POST")
    with urllib.request.urlopen(req) as r:
        return json.loads(r.read())

login = post("/auth/login", {"email": "a@10.com", "password": "12345678"})
token = login["token"]
uid = login["user"]["id"]
print("logged in, user id:", uid)

props = [
    ("Sunny Apartment in Maadi", 3500000, "apartment", "sale", "available", "Maadi, Cairo", "Bright 3-bedroom apartment near Road 9 with a sunny balcony and modern kitchen.", ["Balcony", "Parking", "Elevator", "Security"]),
    ("Family House in New Cairo", 12500000, "house", "sale", "available", "Fifth Settlement, New Cairo", "Spacious 5-bedroom house with private garden and pool in a gated compound.", ["Garden", "Pool", "Garage", "Security"]),
    ("Cozy Studio in Zamalek", 18000, "apartment", "rent", "available", "Zamalek, Cairo", "Furnished studio with Nile view, ideal for singles, close to cafes and embassies.", ["Furnished", "Nile View", "WiFi", "Air Conditioning"]),
    ("Modern Condo in Nasr City", 4200000, "condo", "sale", "pending", "Nasr City, Cairo", "Newly renovated 2-bedroom condo near City Stars mall with open-plan living.", ["Elevator", "Parking", "Air Conditioning"]),
    ("Commercial Office in Dokki", 45000, "commercial", "rent", "available", "Dokki, Giza", "120 sqm office space on a main street, suitable for a clinic or company HQ.", ["Reception", "Parking", "Elevator", "Security"]),
    ("Residential Land in 6th October", 2800000, "land", "sale", "available", "6th of October City, Giza", "600 sqm corner land plot in a developing district, all utilities available.", ["Corner Plot", "Utilities Available"]),
    ("Luxury Villa in Sheikh Zayed", 21000000, "house", "sale", "available", "Sheikh Zayed City, Giza", "Twin house villa with landscaped garden, private pool and smart home system.", ["Pool", "Garden", "Smart Home", "Garage", "Security"]),
    ("Student Apartment in Heliopolis", 9500, "apartment", "rent", "rented", "Heliopolis, Cairo", "2-bedroom apartment near Roxy square, rented to students, available next semester.", ["Furnished", "WiFi", "Air Conditioning"]),
    ("Penthouse in Giza", 9800000, "condo", "sale", "available", "Giza", "Duplex penthouse with terrace overlooking the pyramids, premium finishing.", ["Terrace", "Pyramids View", "Elevator", "Parking"]),
    ("Retail Shop in Alexandria", 60000, "commercial", "rent", "available", "Smouha, Alexandria", "Ground floor retail shop in a busy commercial street with high foot traffic.", ["Storefront", "Storage Room"]),
    ("Chalet in North Coast", 7500000, "house", "sale", "sold", "North Coast", "Sea-view chalet in a well-known resort, 3 bedrooms, sold fully furnished.", ["Sea View", "Furnished", "Pool Access", "Security"]),
    ("Apartment in Mohandessin", 2750000, "apartment", "sale", "available", "Mohandessin, Giza", "Well-maintained 2-bedroom apartment in a quiet street near Lebanon Square.", ["Elevator", "Balcony", "Security"]),
    ("Townhouse in New Capital", 8900000, "house", "sale", "pending", "New Administrative Capital", "Townhouse in the residential district R7, delivery in 2027, installments available.", ["Garden", "Compound", "Security", "Clubhouse"]),
    ("Office Space in Smart Village", 38000, "commercial", "rent", "available", "Smart Village, Giza", "Open-plan office for 15 people in a tech park building with meeting rooms.", ["Meeting Rooms", "Parking", "IT Infrastructure"]),
    ("Apartment in Shubra", 1200000, "apartment", "sale", "available", "Shubra, Cairo", "Affordable 2-bedroom apartment close to the metro station and main services.", ["Metro Nearby", "Elevator"]),
    ("Duplex in Maadi Degla", 22000, "apartment", "rent", "available", "Degla, Maadi, Cairo", "Ground duplex with small garden in leafy Degla, pet friendly.", ["Garden", "Pet Friendly", "Parking", "Air Conditioning"]),
    ("Land in New Alamein", 5400000, "land", "sale", "available", "New Alamein City", "Beachfront land plot suitable for a residential project, clear title.", ["Beachfront", "Clear Title"]),
    ("Apartment in Fifth Settlement", 5600000, "apartment", "sale", "available", "Fifth Settlement, New Cairo", "3-bedroom apartment in a compound near AUC, with clubhouse and kids area.", ["Compound", "Clubhouse", "Parking", "Security"]),
    ("Studio in Downtown Cairo", 7000, "apartment", "rent", "rented", "Downtown, Cairo", "Compact studio in a heritage building near Tahrir Square, currently rented.", ["Furnished", "Heritage Building", "WiFi"]),
    ("Warehouse in 10th of Ramadan", 85000, "commercial", "rent", "available", "10th of Ramadan City", "2000 sqm warehouse with loading dock and 24/7 security in the industrial zone.", ["Loading Dock", "Security", "High Ceiling"]),
]

ok = 0
for i, (name, price, typ, contract, status, loc, desc, feats) in enumerate(props, 1):
    payload = {
        "name": name, "price": price, "type": typ, "contract_type": contract,
        "status": status, "location": loc, "description": desc, "features": feats,
        "image": f"https://picsum.photos/seed/realease{i}/900/600",
        "images": [f"https://picsum.photos/seed/realease{i}a/900/600",
                   f"https://picsum.photos/seed/realease{i}b/900/600"],
        "user_id": uid,
    }
    try:
        r = post("/properties", payload, token)
        ok += 1
        print(i, "OK", name)
    except Exception as e:
        print(i, "FAIL", name, e)

print("created:", ok, "of", len(props))
