# Mock API Data Fetcher with Custom Exceptions

PBL lab project, Brainware University, B.Tech CSE (Artificial Intelligence).

Simulates fetching data from an API and raises two custom exceptions,
`APITimeoutError` and `DataFormatError` (both inherit from `APIError`).
The program catches them with `try` / `except` and keeps running.

## Run

    python mock_api_fetcher.py   # 30 simulated requests (seed 42)
    python test_fetcher.py       # checks each outcome

Requires Python 3.10 or newer. No extra libraries.

Name: TANMAY DAS | Roll No: 25103320205
