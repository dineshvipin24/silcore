import subprocess
import time

print("Starting unbreakable 7-day tunnel...")
while True:
    try:
        # Run localtunnel with a fixed subdomain so the link NEVER changes
        print("Connecting to localtunnel...")
        process = subprocess.Popen(
            "npx --yes localtunnel --port 5000 --subdomain engine-fault-detector-vipin",
            shell=True
        )
        process.wait()
        print("Tunnel crashed or disconnected! Restarting in 3 seconds...")
        time.sleep(3)
    except KeyboardInterrupt:
        print("\nManually stopped by user.")
        break
    except Exception as e:
        print(f"Error: {e}")
        time.sleep(3)
