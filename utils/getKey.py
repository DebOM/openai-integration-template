import subprocess

def get_openai_api_key():
    """
    Reads the 'openai_api_key' from the macOS Keychain.
    Returns the API key as a string.
    """
    try:
        # Run the 'security' command to fetch the key
        result = subprocess.run(
            ["security", "find-generic-password", "-s", "openai_api_key", "-w"],
            check=True,
            capture_output=True,
            text=True
        )
        api_key = result.stdout.strip()
        return api_key
    except subprocess.CalledProcessError as e:
        print(f"Error retrieving API key: {e}")
        print("Error: Could not find 'openai_api_key' in Keychain.")
        return None
