 # Leads AI Opener 
A Python script that reads a list of leads from CSV file, uses Google Gemini AI to write a friendly opening line for each lead, and saves the results in a new CSV file.

 ## Features 
- Reads leads from leads.csv
- Generates a personalised opening line with Gemini AI
- Retries up to 3 times if the API is busy
- Saves result to leads_ai.csv

 ## How to run
1. Install the libraries:
```
pip install requests python-dotenv
```
2. Create a .env file and add your key: 
```
GEMINI_API_KEY=your_key_here
```
3. Run the script:
```
python leads_ai.py
```

 ## Example output
 Sana : Hi Sana, I'm thrilled to help you bring your vision to life within your $5,000 budget!

  ## My Personal Comment
  This is my first GitHub project. I am learning AI-Automation and AI Agent Creation. 

  ## Added Code Blocks
  Added code blocks to my README.