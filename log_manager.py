import json
from datetime import datetime
from hash_utils import generate_hash


class TamperEvidentLog:
    def __init__(self, file_name="logs.json"):
        self.file_name = file_name
        self.logs = self.load_logs()

    def load_logs(self):
        """
        Load logs from JSON file
        """
        try:
            with open(self.file_name, "r") as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            return []

    def save_logs(self):
        """
        Save logs to JSON file
        """
        with open(self.file_name, "w") as f:
            json.dump(self.logs, f, indent=4)

    def add_log(self, event_type, description):
        """
        Add a new log entry
        """
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        # Get previous hash
        if len(self.logs) == 0:
            previous_hash = "0"
        else:
            previous_hash = self.logs[-1]["current_hash"]

        # Create data string for hashing
        data = timestamp + event_type + description + previous_hash

        # Generate current hash
        current_hash = generate_hash(data)

        # Create log entry
        log_entry = {
            "timestamp": timestamp,
            "event_type": event_type,
            "description": description,
            "previous_hash": previous_hash,
            "current_hash": current_hash
        }

        # Append log
        self.logs.append(log_entry)

        # Save to file
        self.save_logs()

        print("✅ Log added successfully!")

    def verify_logs(self):
        """
        Verify integrity of logs
        """
        if len(self.logs) == 0:
            print("⚠️ No logs to verify.")
            return True

        for i in range(len(self.logs)):
            current = self.logs[i]

            # Recalculate hash
            data = (
                current["timestamp"]
                + current["event_type"]
                + current["description"]
                + current["previous_hash"]
            )

            recalculated_hash = generate_hash(data)

            # Check current hash integrity
            if current["current_hash"] != recalculated_hash:
                print(f"❌ Tampering detected at log index {i}")
                return False

            # Check chain integrity (except first log)
            if i > 0:
                previous = self.logs[i - 1]

                if current["previous_hash"] != previous["current_hash"]:
                    print(f"❌ Chain broken at log index {i}")
                    return False

        print("✅ All logs are secure. No tampering detected.")
        return True

    def display_logs(self):
        """
        Display all logs
        """
        if not self.logs:
            print("⚠️ No logs available.")
            return

        for i, log in enumerate(self.logs):
            print(f"\nLog {i}:")
            print(f"Timestamp     : {log['timestamp']}")
            print(f"Event Type    : {log['event_type']}")
            print(f"Description   : {log['description']}")
            print(f"Previous Hash : {log['previous_hash']}")
            print(f"Current Hash  : {log['current_hash']}")