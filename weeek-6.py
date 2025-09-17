import os
import requests
from urllib.parse import urlparse
import uuid

def fetch_image():
    print("Welcome to the Ubuntu-Inspired Image Fetcher 🌍")
    url = input("Please enter the image URL: ").strip()

    # Create the directory if it doesn't exist
    folder_name = "Fetched_Images"
    os.makedirs(folder_name, exist_ok=True)

    try:
        # Try to fetch the image
        response = requests.get(url, timeout=10)
        response.raise_for_status()  # Raises an HTTPError for bad responses

        # Try to get the filename from the URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        # If filename is empty (e.g. the URL ends with '/'), generate one
        if not filename or '.' not in filename:
            filename = f"image_{uuid.uuid4().hex}.jpg"

        # Full path to save image
        image_path = os.path.join(folder_name, filename)

        # Save image in binary mode
        with open(image_path, 'wb') as f:
            f.write(response.content)

        print(f"✅ Image successfully downloaded and saved as: {image_path}")

    except requests.exceptions.MissingSchema:
        print("❌ The URL seems to be invalid. Please enter a valid image URL.")
    except requests.exceptions.HTTPError as http_err:
        print(f"❌ HTTP error occurred: {http_err}")
    except requests.exceptions.ConnectionError:
        print("❌ Network problem — are you connected to the internet?")
    except requests.exceptions.Timeout:
        print("❌ Request timed out. Please try again later.")
    except Exception as e:
        print(f"❌ An unexpected error occurred: {e}")

if __name__ == "__main__":
    fetch_image()
