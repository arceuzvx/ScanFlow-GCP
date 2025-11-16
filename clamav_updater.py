import subprocess

def update_clamav_db():
    print("Updating ClamAV virus definitions...")
    subprocess.run(["freshclam"], check=True)
    print("ClamAV DB updated successfully.")
