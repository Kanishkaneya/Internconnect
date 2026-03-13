from pymongo import MongoClient
import random

# Connect to the same MongoDB you used in Node.js
MONGO_URI = "mongodb+srv://<username>:<password>@cluster.mongodb.net/internconnect"
client = MongoClient(MONGO_URI)
db = client.get_database()
jobs_collection = db.jobs

companies =[
    {"n": "Google", "c": "bg-blue-500", "l": "G"}, 
    {"n": "Microsoft", "c": "bg-blue-600", "l": "M"}
]
rolesData =[
    {"t": "Software Eng Intern", "d": "Engineering", "tags": ["Java", "Python"], "st": "$8,000/mo"},
    {"t": "UI/UX Designer", "d": "Design", "tags": ["Figma", "Research"], "st": "$6,000/mo"}
]
locations = ["Remote", "Bangalore, India", "San Francisco, CA"]
modes =["Remote", "Hybrid", "On-site"]

jobs_to_insert =[]

# Generate Jobs
for i in range(100):
    comp = random.choice(companies)
    role = random.choice(rolesData)
    loc = random.choice(locations)
    mode = "Remote" if loc == "Remote" else random.choice(modes)
    
    jobs_to_insert.append({
        "title": role["t"],
        "company": comp["n"],
        "location": loc,
        "type": mode,
        "department": role["d"],
        "stipend": role["st"],
        "tags": role["tags"],
        "color": comp["c"],
        "letter": comp["l"]
    })

# Insert into MongoDB
jobs_collection.delete_many({}) # Clear old jobs
jobs_collection.insert_many(jobs_to_insert)
print("Successfully inserted 100+ jobs into MongoDB using Python!")