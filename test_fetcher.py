from unittest.mock import patch
from mock_api_fetcher import fetch_data, APITimeoutError, DataFormatError, APIError

with patch("random.choice", return_value="ok"):
    assert fetch_data("u") == {"id": 1, "name": "Asha"}
for outcome, exc in [("timeout", APITimeoutError), ("bad_format", DataFormatError)]:
    with patch("random.choice", return_value=outcome):
        try:
            fetch_data("u")
            raise SystemExit(f"{outcome}: no exception raised")
        except exc as err:
            assert isinstance(err, APIError)  # both caught by the base class
print("All checks passed")
