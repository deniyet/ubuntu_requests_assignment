import requests
import os
from urllib.parse import urlparse

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")
    
    # Ask the user for the image link
    url = input("Please enter the image URL: ")

    try:
        # Create folder if not there
        os.makedirs("Fetched_Images", exist_ok=True)

        # Get the image
        response = requests.get(url, timeout=10)
        response.raise_for_status()   # This will stop bad connections

        # Find a name for the image
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        # If URL has no name, use a default
        if filename == "":
            filename = "downloaded_image.jpg"

        # Save image in the folder
        filepath = os.path.join("Fetched_Images", filename)
        with open(filepath, "wb") as file:
            file.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")
        print("\nConnection strengthened. Community enriched.")

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An error occurred: {e}")

if __name__ == "__main__":
    main()
