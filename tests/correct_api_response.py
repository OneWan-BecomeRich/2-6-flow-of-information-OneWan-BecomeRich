import pytest
from common_setup import run_test

def test_correct_api_response():
    run_test("Please ensure that your are pasting all of your api response data into the app.py file.")

if __name__ == '__main__':
    pytest.main()