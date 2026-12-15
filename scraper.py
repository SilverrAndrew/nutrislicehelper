import requests
from datetime import date, timedelta
import csv


# CONFIGURATION
# ------------------------------
DISTRICT = "colorado-diningmenus"
DINING_HALL_SLUG = "village-center-dining"  # Change this to any dining hall
TODAY = date.today()
DAYS_TO_FETCH = 7  # Fetch next 7 days
OUTPUT_FILE = f"nutrislice_menu_{DINING_HALL_SLUG}_{TODAY}.csv"

print(f"🍽️  NutriSlice Menu to Spreadsheet Exporter")
print(f"{'='*60}")
print(f"District: {DISTRICT}")
print(f"Dining Hall: {DINING_HALL_SLUG}")
print(f"Date: {TODAY}")
print(f"{'='*60}\n")


# STEP 1: Get school details
# ------------------------------
print("📋 Fetching school information...")
schools_url = f"https://{DISTRICT}.api.nutrislice.com/menu/api/schools/"

try:
    response = requests.get(schools_url, timeout=10)
    response.raise_for_status()
    schools = response.json()
    
    school_info = None
    for school in schools:
        if school.get('slug') == DINING_HALL_SLUG:
            school_info = school
            break
    
    if not school_info:
        print(f"❌ Could not find dining hall: {DINING_HALL_SLUG}")
        print(f"Available dining halls:")
        for school in schools:
            print(f"   - {school.get('slug')}")
        exit(1)
    
    school_id = school_info['id']
    menu_type = school_info['active_menu_types'][0]
    menu_type_id = menu_type['id']
    
    print(f"✅ Found: {school_info['name']}\n")
    
except Exception as e:
    print(f"❌ Error: {e}")
    exit(1)

# ------------------------------
# STEP 2: Fetch menu data for multiple days
# ------------------------------
print(f"📥 Fetching menu data for next {DAYS_TO_FETCH} days...")

all_menu_data = []

for day_offset in range(DAYS_TO_FETCH):
    fetch_date = TODAY + timedelta(days=day_offset)
    
    API_URL = (
        f"https://{DISTRICT}.api.nutrislice.com"
        f"/menu/api/weeks/school/{school_id}/menu-type/{menu_type_id}/"
        f"{fetch_date.year}/{fetch_date.month}/{fetch_date.day}/"
    )
    
    try:
        response = requests.get(API_URL, timeout=10)
        response.raise_for_status()
        menu_data = response.json()
        all_menu_data.append(menu_data)
        
        # Count items for this day
        item_count = sum(
            len([item for item in day.get("menu_items", []) if item.get("food")])
            for day in menu_data.get("days", [])
        )
        print(f"   ✅ {fetch_date}: Found {item_count} food items")
        
    except Exception as e:
        print(f"   ⚠️  {fetch_date}: Error - {e}")

print(f"\n✅ Successfully fetched menu data for {len(all_menu_data)} days!")


# STEP 3: Process and export to CSV
# ------------------------------
print(f"\n📊 Processing menu items...")

# Define CSV columns
csv_columns = [
    'Date', 'Station', 'Category', 'Food Name', 'Serving Size', 'Ingredients',
    'Calories', 'Calories from Fat',
    'Total Fat (g)', 'Saturated Fat (g)', 'Trans Fat (g)',
    'Cholesterol (mg)', 'Sodium (mg)', 'Potassium (mg)',
    'Total Carbs (g)', 'Dietary Fiber (g)', 'Sugars (g)', 'Added Sugars (g)',
    'Protein (g)',
    'Vitamin A', 'Vitamin C', 'Vitamin D (mcg)',
    'Calcium (mg)', 'Iron (mg)',
    'Thiamin (mg)', 'Riboflavin (mg)', 'Niacin (mg)',
    'Vitamin B6 (mg)', 'Folate (mcg)', 'Vitamin B12 (mcg)',
    'Phosphorus (mg)', 'Magnesium (mg)', 'Zinc (mg)', 'Selenium (mcg)'
]

# Collect all menu items
all_rows = []
station_counts = {}

# Process all fetched days
for menu_data in all_menu_data:
    if "days" in menu_data and menu_data["days"]:
        for day in menu_data["days"]:
            day_date = day.get('date', 'Unknown')
            menu_items = day.get("menu_items", [])
            
            print(f"\n📅 Processing {day_date}: {len(menu_items)} total items")
            
            items_processed = 0
            items_skipped = 0
            current_station = "Unknown"
            
            for item in menu_items:
                # Track station headers
                if item.get("is_station_header"):
                    current_station = item.get("text", "Unknown Station")
                    station_counts[current_station] = station_counts.get(current_station, 0)
                    print(f"   🏪 Station: {current_station}")
                    items_skipped += 1
                    continue
                
                food = item.get("food")
                
                # Skip section headers and items without food data
                if not food or item.get("is_section_title"):
                    items_skipped += 1
                    continue
                
                food_name = food.get("name", "Unknown")
                category = food.get("food_category", "Other")
                
                # Count items per station
                station_counts[current_station] = station_counts.get(current_station, 0) + 1
                
                # Try multiple possible locations for nutrition data
                nutrition = (
                    food.get("rounded_nutrition_info") or 
                    food.get("nutrition_info") or 
                    food.get("rounded_nutritionals") or
                    {}
                )
                
                # If still no nutrition data, check the item level
                if not nutrition:
                    nutrition = (
                        item.get("rounded_nutrition_info") or
                        item.get("nutrition_info") or
                        {}
                    )
                
                items_processed += 1
                
                # Build row data
                def get_value(key):
                    val = nutrition.get(key)
                    return val if val not in [None, ''] else ''
                
                # Get serving size from serving_size_info
                serving_info = food.get('serving_size_info', {})
                serving_size = f"{serving_info.get('serving_size_amount', '')} {serving_info.get('serving_size_unit', '')}".strip()
                
                # Get ingredients - try multiple possible fields
                ingredients = (
                    food.get('ingredients') or 

                    ''
                )
                
                row = {
                    'Date': day_date,
                    'Station': current_station,
                    'Category': category,
                    'Food Name': food_name,
                    'Serving Size': serving_size or get_value('serving_size'),
                    'Ingredients': ingredients,
                    'Calories': get_value('calories'),
                    'Calories from Fat': get_value('calories_from_fat'),
                    'Total Fat (g)': get_value('g_fat'),
                    'Saturated Fat (g)': get_value('g_saturated_fat'),
                    'Trans Fat (g)': get_value('g_trans_fat'),
                    'Cholesterol (mg)': get_value('mg_cholesterol'),
                    'Sodium (mg)': get_value('mg_sodium'),
                    'Potassium (mg)': get_value('mg_potassium'),
                    'Total Carbs (g)': get_value('g_carbs'),
                    'Dietary Fiber (g)': get_value('g_fiber'),
                    'Sugars (g)': get_value('g_sugar'),
                    'Added Sugars (g)': get_value('g_added_sugar'),
                    'Protein (g)': get_value('g_protein'),
                    'Vitamin A': get_value('iu_vitamin_a') or get_value('re_vitamin_a') or get_value('mcg_vitamin_a'),
                    'Vitamin C': get_value('mg_vitamin_c'),
                    'Vitamin D (mcg)': get_value('mg_vitamin_d') or get_value('mcg_vitamin_d'),
                    'Calcium (mg)': get_value('mg_calcium'),
                    'Iron (mg)': get_value('mg_iron'),
                    'Thiamin (mg)': get_value('mg_thiamin'),
                    'Riboflavin (mg)': get_value('mg_riboflavin'),
                    'Niacin (mg)': get_value('mg_niacin'),
                    'Vitamin B6 (mg)': get_value('mg_vitamin_b6'),
                    'Folate (mcg)': get_value('mcg_folate'),
                    'Vitamin B12 (mcg)': get_value('mcg_vitamin_b12'),
                    'Phosphorus (mg)': get_value('mg_phosphorus'),
                    'Magnesium (mg)': get_value('mg_magnesium'),
                    'Zinc (mg)': get_value('mg_zinc'),
                    'Selenium (mcg)': get_value('mcg_selenium')
                }
                
                all_rows.append(row)
            
            print(f"   ✅ Processed: {items_processed} items, Skipped: {items_skipped} headers/sections")

# Print station summary
print(f"\n Station Summary:")
for station, count in sorted(station_counts.items(), key=lambda x: x[1], reverse=True):
    print(f"   {station}: {count} items")


print(f"\n💾 Writing to CSV file: {OUTPUT_FILE}")

with open(OUTPUT_FILE, 'w', newline='', encoding='utf-8') as csvfile:
    writer = csv.DictWriter(csvfile, fieldnames=csv_columns)
    writer.writeheader()
    writer.writerows(all_rows)

print(f"\n✅ Successfully exported {len(all_rows)} menu items!")
print(f" File saved as: {OUTPUT_FILE}")
print(f"\n Next steps:")
print(f"   1. Open Google Sheets (sheets.google.com)")
print(f"   2. Create a new spreadsheet")
print(f"   3. Go to File > Import")
print(f"   4. Upload > Select '{OUTPUT_FILE}'")
print(f"   5. Choose 'Replace spreadsheet' and click 'Import data'")
print(f"\n{'='*60}")
print("✅ Export complete!")