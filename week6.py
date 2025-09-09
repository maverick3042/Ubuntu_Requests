import requests
import os
from urllib.parse import urlparse
import hashlib

def main():
    print("Welcome to the Ubuntu Image Fetcher")
    print("A tool for mindfully collecting images from the web\n")
    
    # Prompt user for one or multiple URLs
    urls = input("Please enter image URLs (separate multiple URLs with commas): ").split(",")
    urls = [u.strip() for u in urls if u.strip()]
    
    # Create directory if it doesn't exist
    os.makedirs("Fetched_Images", exist_ok=True)
    
    for url in urls:
        try:
            # Fetch the image
            response = requests.get(url, timeout=10)
            response.raise_for_status()  # Raise exception for bad status codes
            
            # Precaution: Check content type
            content_type = response.headers.get("Content-Type", "")
            if not content_type.startswith("image/"):
                print(f"✗ Skipped {url} (not an image, content type: {content_type})")
                continue
            
            # Extract filename from URL or generate one
            parsed_url = urlparse(url)
            filename = os.path.basename(parsed_url.path)
            if not filename:
                filename = "downloaded_image.jpg"
            
            # Prevent duplicates: hash the content
            filehash = hashlib.md5(response.content).hexdigest()
            filename = f"{filehash[:10]}_{filename}"
            
            filepath = os.path.join("Fetched_Images", filename)
            
            if os.path.exists(filepath):
                print(f"✗ Duplicate detected: {filename} already exists.")
                continue
            
            # Save the image
            with open(filepath, 'wb') as f:
                f.write(response.content)
                
            print(f"✓ Successfully fetched: {filename}")
            print(f"✓ Image saved to {filepath}")
            
        except requests.exceptions.RequestException as e:
            print(f"✗ Connection error while fetching {url}: {e}")
        except Exception as e:
            print(f"✗ An error occurred while processing {url}: {e}")
    
    print("\nConnection strengthened. Community enriched.")

if __name__ == "__main__":
    main()
    
