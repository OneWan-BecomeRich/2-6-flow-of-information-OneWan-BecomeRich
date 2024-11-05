import subprocess
import pytest

# Define the command to execute your Python script
command = ["python", "app.py"]

# Function to execute the command and capture output
def run_program():
    result = subprocess.run(command, text=True, capture_output=True)
    return result.stdout


# Test: Ensure output is one of "programming", "general", or "dad"
def test_output_type():
    output = run_program()
    valid_types = ["programming", "general", "dad"]

    assert any(output.strip() == vtype for vtype in valid_types) , \
        f"Output test failed. Expected one of {valid_types}, but got '{output.strip()}'"


if __name__ == "__main__":
    pytest.main()
