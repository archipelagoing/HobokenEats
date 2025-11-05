import requests, pandas as pd, time

API_KEY = "AIzaSyCmKNSDdMr8JZHka6caR1vWm38sqTtuhHM"
url = "https://maps.googleapis.com/maps/api/place/textsearch/json"
params = {"query": "restaurants in Hoboken, NJ", "key": API_KEY}

all_results = []
while True:
    res = requests.get(url, params=params)
    data = res.json()
    all_results.extend(data["results"])
    if "next_page_token" not in data:
        break
    time.sleep(2)
    params = {"pagetoken": data["next_page_token"], "key": API_KEY}

df = pd.DataFrame([{
    "Name": r["name"],
    "Address": r["formatted_address"],
    "Latitude": r["geometry"]["location"]["lat"],
    "Longitude": r["geometry"]["location"]["lng"],
    "Rating": r.get("rating"),
    "Price": r.get("price_level"),
    "Types": ", ".join(r["types"])
} for r in all_results])

df.to_csv("data/hoboken_restaurants.csv", index=False)
print(f"✅ Saved {len(df)} restaurants.")
