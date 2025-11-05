🌍 Project: Hoboken Restaurant Data Visualizer (Power BI)

Goal:
Interactive Power BI dashboard that maps every restaurant in Hoboken, NJ — showing their details (menu items, price, ratings, nutritional info), and letting users filter by cuisine, cost, or calorie content.

🧩 PHASE 1 — Plan & Setup
1️⃣ Define Your End Goal

        You want:

        A map of all Hoboken restaurants

        Filters for cuisine, price, and calories

        Menu table (optional)

        Data automatically refreshed (optional)

2️⃣ Create Folders

        On your computer (or Google Drive), create:

        hoboken-map/
        │
        ├── data/
        │   └── hoboken_restaurants.csv
        │
        ├── scripts/
        │   └── fetch_places.py
        │
        ├── visuals/
        │   └── PowerBI_dashboard.pbix
        └── README.md


        Keeps your workflow tidy.

🧭 PHASE 2 — Get the Restaurant Data
3️⃣ Enable Google Places API (Best Source)

        a. Go to Google Cloud Console

        b. Create a project

        c. Enable both:

            ✅ Places API (classic)

            ✅ Places API (New)

        d. Create an API key

            Link billing (you won’t be charged under $200 credit)

             ✅ This ensures you can call textsearch/json properly.

4️⃣ Write a Python Script to Fetch Data

        Use this working version (after your API key is fixed):

        import requests, pandas as pd, time

        API_KEY = "YOUR_API_KEY"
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

🍽️ PHASE 3 — (Optional) Enrich the Data
5️⃣ Add Menu or Nutrition Info (Optional)

        You can use:

        Spoonacular API (https://spoonacular.com/food-api
        )
        → For dish nutrition.

        RapidAPI Restaurant Menu API
        → To pull basic menu data for top restaurants.

        Merge the datasets using Restaurant Name as a key in pandas.

📊 PHASE 4 — Build Power BI Dashboard
        6️⃣ Import the Data

        Open Power BI Desktop.

        Go to Home → Get Data → Text/CSV.

        Select your hoboken_restaurants.csv.

        You’ll now have a clean dataset to visualize.

        7️⃣ Create Visuals

        Main visuals to add:

        Purpose	Visual Type	Fields
        Map of Hoboken	Map	Latitude, Longitude, Name (tooltip)
        Cuisine Filter	Slicer	Types
        Price Filter	Slicer	Price
        Restaurant Table	Table	Name, Rating, Price, Address
        Nutrition Breakdown	Bar chart	Calories, Fat, Protein (if added)

        Add titles, color themes, and slicers for an interactive experience.

⚙️ PHASE 5 — Automate (Optional)
        8️⃣ Auto-refresh Data

        If you want it to refresh daily:

        Create a scheduled Python job using Power Automate, Task Scheduler, or Colab notebook + cron.

        Update the CSV each day.

        In Power BI, set up a data refresh from that file or a cloud source (e.g. Google Drive or OneDrive).

🎯 PHASE 6 — Deliverables
        File	Description
        hoboken_restaurants.csv	Clean dataset from Google Places
        fetch_places.py	Script to re-fetch data
        PowerBI_dashboard.pbix	Main visual report
        README.md	Instructions + methodology
🧠 PHASE 7 — Optional Enhancements

        If you want to make this hackathon- or research-ready:

        Add heatmaps for restaurant density.

        Use Azure Maps visual in Power BI for a better UI.

        Integrate with OpenStreetMap to show nearby transit stops.

        Include live API connection (via Power Query → Web).
--------------------------------------------------------------------
        🔑 Summary Roadmap
        Phase	Focus	Tools
        1	Setup folders & goal	File system
        2	Fetch data	Google Places API + Python
        3	Enrich data	Spoonacular / RapidAPI
        4	Visualize	Power BI
        5	Automate	Python + Power Automate
        6	Present	Dashboard + CSV