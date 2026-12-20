import os 
import requests 
import csv 
import time
from dotenv import load_dotenv
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
url = "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent"
def ask_ai(prompt):
    headers = {"x-goog-api-key": api_key}
    body =  {"contents": [{"parts": [{"text": prompt}]}]}
    for attempt in range(3):
        response = requests.post(url, headers=headers, json=body)
        if response.status_code == 200:
            break
        print("Error", response.status_code, "- retrying...") 
        time.sleep(5)
    if response.status_code != 200:
        return "Error"
    data = response.json()
    parts = data["candidates"][0]["content"]["parts"]
    text = ""
    for part in parts:
        text = text + part.get("text","")
    return text 
with open("leads.csv") as file:
    reader = csv.DictReader(file)
    with open("leads_ai.csv" , "w", newline="") as out:
        writer = csv.writer(out)
        writer.writerow(["name", "opening_line"])
        for lead in reader:
            name = lead["name"]
            prompt = f"Write a one-sentence friendly opening line for an email to {name}, who has a budget of ${lead['budget']}. Return only the line, nothing else."
            line = ask_ai(prompt)
            print(lead["name"], ":", line) 
            writer.writerow([name, line]) 