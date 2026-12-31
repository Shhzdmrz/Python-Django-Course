# API Data Fetcher

Gets 10 users from a free practice API (jsonplaceholder.typicode.com), keeps the useful
parts (name, email, city, company) and saves them as JSON, CSV and an Excel report.

## Setup
```bash
python -m venv venv
venv\Scripts\activate          # Mac/Linux: source venv/bin/activate
pip install -r requirements.txt
```

## Run
```bash
python main.py                 # JSON + CSV in the data folder
python main.py --limit 5       # only 5 users
python main.py --excel         # also data/users_report.xlsx
```

## Files
| File | What it is |
|---|---|
| step1_simple.py | the whole idea as one plain script |
| step2_safe.py | same, but handles no internet, slow API and errors |
| step3_excel.py | reads the CSV with pandas and makes the Excel report |
| main.py | the final version: same steps as functions, with options |
