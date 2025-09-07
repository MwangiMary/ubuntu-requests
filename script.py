import requests
import os
from urllib.parse import urlparse
import hashlib

def get_unique_filename(directory, filename):
    base, ext = os.path.splitext(filename)
    counter = 1
    new_filename = filename
    while os.path.exists(os.path.join(directory, new_filename)):
        new_filename = f"{base}_{counter}{ext}"
        counter += 1
    return new_filename

def download_image(url, directory="Fetched_Images"):
    # Create directory if it doesn't exist
    os.makedirs(directory, exist_ok=True)

    try:
        headers = {'User-Agent': 'UbuntuImageFetcher/1.0 (+https://github.com/Ubuntu_Requests)'}
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()

        # Only save if content type is image/*
        content_type = response.headers.get('Content-Type', '')
        if not content_type.startswith('image/'):
            print(f"✗ The URL does not point to an image resource: {content_type}")
            return None

        # Extract filename from URL or generate one using hash of URL
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)
        if not filename or '.' not in filename:
            # Generate filename from the hash of the URL with proper extension
            ext = content_type.split('/')[-1]
            hash_digest = hashlib.sha256(url.encode()).hexdigest()[:10]
            filename = f"image_{hash_digest}.{ext}"

        # Prevent overwriting by ensuring unique filename
        filename = get_unique_filename(directory, filename)

        # Save image in binary mode
        filepath = os.path.join(directory, filename)
        with open(filepath, 'wb') as f:
            f.write(response.content)

        print(f"✓ Successfully fetched: {filename}")
        print(f"✓ Image saved to {filepath}")
        return filepath

    except requests.exceptions.RequestException as e:
        print(f"✗ Connection error: {e}")
    except Exception as e:
        print(f"✗ An error occurred: {e}")
    return None

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")

    url = input("Please enter the image URL: ").strip()
    if not url:
        print("✗ No URL entered. Exiting.")
        return

    filepath = download_image(url)

    if filepath:
        print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
