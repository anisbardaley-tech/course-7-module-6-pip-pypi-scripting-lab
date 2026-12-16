from datetime import datetime

import requests

# Optional data source used when the script is run directly.
LOG_DATA = ["User logged in", "User updated profile", "Report exported"]


def generate_log(data):
    """
    Generate a dated log file from a list of log entries.

    Args:
        data (list[str]): Log messages to write to the file.

    Returns:
        str: The generated log filename.

    Raises:
        ValueError: If data is not a list.
    """
    # STEP 1: Validate input
    if not isinstance(data, list):
        raise ValueError("Input must be a list of log entries.")

    # STEP 2: Generate a filename with today's date (e.g., "log_20250408.txt")
    filename = f"log_{datetime.now().strftime('%Y%m%d')}.txt"

    # STEP 3: Write the log entries to a file using File I/O
    with open(filename, "w") as file:
        for entry in data:
            file.write(f"{entry}\n")

    # STEP 4: Print a confirmation message with the filename
    print(f"Log written to {filename}")

    return filename


def fetch_data():
    """
    Fetch sample post data from a public API.

    Returns:
        dict: Parsed JSON response, or an empty dict on failure.
    """
    response = requests.get("https://jsonplaceholder.typicode.com/posts/1", timeout=10)
    if response.status_code == 200:
        return response.json()
    return {}


if __name__ == "__main__":
    # Generate a local log file using the default log data.
    generate_log(LOG_DATA)

    # Demonstrate external package usage by fetching sample API data.
    post = fetch_data()
    print("Fetched Post Title:", post.get("title", "No title found"))
