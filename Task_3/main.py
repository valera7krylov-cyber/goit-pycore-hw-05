from pathlib import Path
import sys


# Parse one log line into dictionary
def parse_log_line(line):

    # Split log line into parts
    parts = line.split()

    # Join message text starting from fourth element
    message = " ".join(parts[3:])

    # Return parsed log data
    return {
        "date": parts[0],
        "time": parts[1],
        "level": parts[2],
        "message": message
    }


# Load logs from file
def load_logs(file_path):

    # Create empty list for logs
    logs = []

    # Open log file for reading
    with open(file_path, 'r', encoding='utf-8') as file:

        # Iterate through file lines
        for line in file:

            # Remove extra spaces and newline symbol
            line = line.strip()

            # Skip empty lines
            if line:

                # Parse line and add result to logs list
                logs.append(parse_log_line(line))

    return logs


# Count logs by logging level
def count_logs_by_level(logs):

    # Create empty dictionary for counts
    counts = {}

    # Iterate through logs
    for log in logs:

        # Get current log level
        level = log["level"]

        # Increase count if level already exists
        if level in counts:

            counts[level] += 1

        # Create new level with count 1
        else:

            counts[level] = 1

    return counts


# Filter logs by selected level
def filter_logs_by_level(logs, level):

    # Return filtered logs list
    return list(filter(

        # Compare log level with user input
        lambda log: log["level"] == level.upper(),

        logs
    ))


# Display formatted statistics table
def display_log_counts(counts):

    print("Log level      | Count")
    print("----------------|------")

    # Print each log level and count
    for level, count in counts.items():

        print(f"{level:<16}| {count}")


# Run script only if file executed directly
if __name__ == "__main__":

    try:

        # Get file path from command line arguments
        file_path = Path(sys.argv[1])

        # Load logs from file
        logs = load_logs(file_path)

        # Count logs by level
        counts = count_logs_by_level(logs)

        # Display statistics table
        display_log_counts(counts)

        # Check if user entered log level argument
        if len(sys.argv) > 2:

            # Get selected log level
            level = sys.argv[2]

            # Filter logs by level
            filtered_logs = filter_logs_by_level(logs, level)

            # Handle empty filtered result
            if not filtered_logs:

                print("No logs found for this level")

            else:

                # Print selected log level header
                print(f"\nLog details for the level '{level.upper()}':")

                # Display filtered logs
                for log in filtered_logs:

                    print(

                        f"{log['date']} "

                        f"{log['time']} - "

                        f"{log['message']}"

                    )

    # Handle missing file
    except FileNotFoundError:

        print("File not found")

    # Handle missing command line arguments
    except IndexError:

        print("Specify the path to the file")