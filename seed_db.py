import os
import re
from pymongo import MongoClient

def parse_colleges_js(filepath):
    with open(filepath, 'r') as f:
        content = f.read()
    
    # Extract the colleges array block
    array_match = re.search(r'const colleges = \[\s*(.*?)\s*\];', content, re.DOTALL)
    if not array_match:
        raise ValueError("Could not find colleges array in JS file")
    
    array_content = array_match.group(1)
    
    # Find all object definition contents: { ... }
    objects = re.findall(r'\{\s*(.*?)\s*\}', array_content, re.DOTALL)
    
    parsed_colleges = []
    for obj in objects:
        # Match keys and values. Values can be double quoted strings, single quoted strings, or integers.
        # e.g., name: "VJTI Mumbai", cityRank: 1
        pairs = re.findall(r'(\w+)\s*:\s*(?:"([^"]*)"|\'([^\']*)\'|(\d+))\s*', obj)
        d = {}
        for k, v_double, v_single, v_num in pairs:
            if v_double:
                val = v_double
            elif v_single:
                val = v_single
            elif v_num:
                val = int(v_num)
            else:
                val = ""
            d[k] = val
        if d:
            parsed_colleges.append(d)
            
    return parsed_colleges

def seed():
    # Connect to MongoDB
    mongo_uri = os.environ.get("MONGODB_URI", "mongodb://localhost:27017/")
    print(f"Connecting to MongoDB at {mongo_uri}...")
    client = MongoClient(mongo_uri)
    db = client['app']
    colleges_collection = db['colleges']
    
    # Read and parse college.js
    js_path = os.path.join(os.path.dirname(__file__), 'static', 'js', 'college.js')
    if not os.path.exists(js_path):
        print(f"Error: college.js not found at {js_path}")
        return
        
    try:
        colleges = parse_colleges_js(js_path)
        print(f"Successfully parsed {len(colleges)} colleges from college.js.")
    except Exception as e:
        print(f"Error parsing JS file: {e}")
        return
        
    if not colleges:
        print("No colleges found to seed.")
        return
        
    # Map and prepare colleges for the schema expected by templates/college.html
    # college.html expects: name, location (city), description (ranks), link, rank (cityRank)
    mapped_colleges = []
    for c in colleges:
        mapped = {
            "name": c.get("name", "Unknown College"),
            "location": c.get("city", "Unknown City"),
            "description": f"City Rank: {c.get('cityRank', 0)}, State Rank: {c.get('stateRank', 0)}",
            "link": c.get("learnMoreUrl", "#"),
            "rank": c.get("cityRank", 999)
        }
        mapped_colleges.append(mapped)
        
    # Seed Database
    # Delete existing colleges to avoid duplicates if re-running
    colleges_collection.delete_many({})
    result = colleges_collection.insert_many(mapped_colleges)
    print(f"Seeded {len(result.inserted_ids)} colleges into MongoDB 'app' database under 'colleges' collection.")

if __name__ == '__main__':
    seed()
