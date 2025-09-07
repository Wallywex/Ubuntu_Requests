#importing dependencies
import os
import requests
from urllib.parse import urlparse
import uuid

#Function to fetch Image
#Prompt user for image url
def fetch_image():
    url = input("Enter the URL of the image: ").strip()

    #Create directory if it doesnt exist
    save_dir = "Fetched_Images"
    os.makedirs(save_dir, exist_ok=True)

    try :
        
        # Fetch Image with requests ( I added User-Agent to avoid 403 error from stubborn servers)
        headers = {"User-Agent": "Mozilla/5.0"}
        response = requests.get(url, timeout=10)
        response.raise_for_status()#This is to raise error for bad status codes.


        #Extract filename from url
        parsed_url = urlparse(url)
        filename = os.path.basename(parsed_url.path)

        #If no file name, generate one
        if not filename:
            filename = f'image_{uuid.uuid4().hex}.jpg'
        # Path where file will be saved
        filepath = os.path.join(save_dir, filename)

        # Save image in binary mode
        with open (filepath, "wb") as f :
            f.write(response.content)
        
        print(f'Image succesfully saved as {filepath}')

    except requests.exceptions.RequestException as e :
        print(f'Error fetching the image: {e}')
    except Exception as e:
        print(f'Unexpected Error: {e}')

if __name__ =="__main__" :
    fetch_image()


