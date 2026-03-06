import requests

def get_joke():
    url = "https://icanhazdadjoke.com/"
    headers = {"Accept": "application/json"}

    try:
        response = requests.get(url, headers=headers, timeout=5)
        response.raise_for_status()
        data = response.json()
        return data.get("joke", "No joke found.")
    except requests.exceptions.RequestException as e:
        return f"API request failed: {e}"
