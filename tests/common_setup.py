import subprocess
import requests
import json
import socket
import os
import platform
import sys

def check_internet_connection():
    """Check if there is an active internet connection."""
    try:
        # Try to connect to a known server (Google's public DNS server)
        socket.create_connection(("8.8.8.8", 53), timeout=5)
        return True
    except OSError:
        return False

def run_program():
    """Run the student's program using subprocess and return the output."""
    # Convert the inputs into a single string, each input followed by a newline

    # Determine the command based on the operating system
    command = [sys.executable, 'app.py']

    try:
        # Run the student's program and capture output
        result = subprocess.run(
            command,
            text=True,
            capture_output=True,
            check=True  # If check is True and the exit code was non-zero, it raises a CalledProcessError
        )
        return result.stdout  # Capture standard output
    except subprocess.CalledProcessError as e:
        return f"Error: {e.stderr}"  # Return the error message from stderr
    except Exception as e:
        return f"Unexpected error: {str(e)}"  # Handle any other exceptions

def pre_test_setup():
    test_points_awarded = None
    test_feedback = {}
    test_response_data = None

    test_output = run_program()

    script_dir = os.path.dirname(os.path.abspath(__file__))
    app_path = os.path.join(script_dir, '..', 'app.py')
    test_app_path = os.path.join(script_dir, 'test_app.py')

    autograding_config_path = os.path.join(script_dir, '..', '.github', 'classroom', 'autograding.json')

    if check_internet_connection():
        try:
            # Read the contents of the files
            with open(app_path, 'r') as f:
                student_code = f.read()
            with open(test_app_path, 'r') as f:
                pytest_code = f.read()
            with open(autograding_config_path, 'r') as f:
                autograding_config = json.load(f)

            # Prepare the data for the POST request
            data = {
                "studentCode": student_code,
                "pytestCode": pytest_code,
                "autogradingConfig": json.dumps(autograding_config),
                "terminalOutputs": test_output,
                "studentRepositoryName": os.path.basename(os.getcwd())

            }

            # Send the POST request
            response = requests.post('https://autograding-api-next.vercel.app/api/autograde', json=data)
            response.raise_for_status()  # Raise an exception for HTTP errors

            # Parse the response
            test_response_data = response.json()

            # Store the points awarded for each test
            test_points_awarded = test_response_data["totalPointsAwarded"]

        except (requests.exceptions.RequestException, json.JSONDecodeError) as e:
            print(f"API call failed: {e}")
            print("Proceeding without API response. Run the test again with a working API to receive more user-friendly feedback.")

    if check_internet_connection() and test_response_data:
        # Print the results in a well-formatted manner
        test_feedback = (
            "\nTest Results:\n"
            + "\n".join(
                [
                    f"Test Name: {test['name']}\nPoints Awarded: {test['pointsAwarded']}\nFeedback: {test['feedback']}\n"
                    for test in test_response_data["tests"]
                ]
            )
            + f"\nTotal Points Awarded: {test_response_data['totalPointsAwarded']}\n"
            + f"Total Points Possible: {test_response_data['totalPointsPossible']}\n"
            + "\nSpecific Code Feedback:\n"
            + "\n".join(
                [
                    f"{feedback['feedback']}\nRecommendation: {feedback['recommendation']}\n"
                    for feedback in test_response_data["specificCodeFeedback"]["code"]
                ]
            )
            + "\nGeneral Feedback:\n"
            + test_response_data["specificCodeFeedback"]["general"]
        )
    else:
        print("No active internet connection or API response. Run the test again with an active internet connection and a working API to receive more user-friendly feedback.")

    return test_output, test_points_awarded, test_feedback, test_response_data

def run_test(offline_feedback):
    test_output, test_points_awarded, test_feedback, test_response_data = pre_test_setup()
    output = test_output

    script_dir = os.path.dirname(os.path.abspath(__file__))
    autograding_config_path = os.path.join(script_dir, '..', '.github', 'classroom', 'autograding.json')

    # Load points from autograding.json
    with open(autograding_config_path, 'r') as f:
        autograding_config = json.load(f)

    # Access the points value of the first test
    expected_points = autograding_config["tests"][0]["points"] if autograding_config["tests"] else 0

    if check_internet_connection():
        assert test_points_awarded == expected_points, test_feedback
    else:
        assert offline_feedback in output.strip(), offline_feedback