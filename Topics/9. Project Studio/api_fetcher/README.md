# API Data Fetcher

Fetches users from [JSONPlaceholder](https://jsonplaceholder.typicode.com), flattens the nested JSON,
and saves clean JSON, CSV and (optionally) an Excel summary.

## Setup
```
py -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## Usage
```
python main.py                    # all users -> data/
python main.py --limit 5 --excel  # 5 users + Excel summary
python main.py --help
```

## Project structure
- `main.py` command-line options and the main flow
- `client.py` `APIClient` class with timeouts and a `@retry` decorator
- `storage.py` save to JSON and CSV
- `report.py` pandas Excel summary

## What I learned
- Flattening nested JSON into rows
- Handling timeouts and connection errors without crashing
- Writing a retry decorator
