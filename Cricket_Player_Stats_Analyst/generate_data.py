
import pandas as pd
import random
import os

# Create data folder
os.makedirs("data", exist_ok=True)

# Player names
players = [
    "Virat Kohli",
    "Rohit Sharma",
    "KL Rahul",
    "Hardik Pandya",
    "Jasprit Bumrah",
    "Shubman Gill",
    "Ravindra Jadeja",
    "Suryakumar Yadav",
    "MS Dhoni",
    "Rishabh Pant"
]

# Teams and formats
teams = ["India", "Australia", "England", "Pakistan"]
formats = ["T20", "ODI", "Test"]

# Generate cricket records
data = []

for i in range(100):
    data.append({
        "player": random.choice(players),
        "team": random.choice(teams),
        "format": random.choice(formats),
        "matches": random.randint(10, 100),
        "runs": random.randint(100, 5000),
        "strike_rate": round(random.uniform(60, 180), 2),
        "wickets": random.randint(0, 150),
        "economy": round(random.uniform(3, 10), 2)
    })

# Convert into DataFrame
df = pd.DataFrame(data)

# Save CSV file
df.to_csv("data/player_stats.csv", index=False)

# Display success message
print("SUCCESS! 100 cricket records created.")

print("\nFirst 5 records:")
print(df.head())

print("\nDataset Information:")
print(df.info())

