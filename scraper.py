import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

# --- INITIALIZATION ---
base_url = "http://quotes.toscrape.com"
current_url = base_url
all_quotes = []  # Our "bucket" to store data in RAM
page_count = 1

print("--- STARTING THE SCRAPER ---")

# --- THE SCRAPING LOOP ---
while current_url:
    print(f"Scraping Page {page_count}: {current_url}")
    
    # Send request and parse HTML
    try:
        response = requests.get(current_url)
        response.raise_for_status() # Check if the website actually loaded
    except Exception as e:
        print(f"Error loading page: {e}")
        break

    soup = BeautifulSoup(response.text, 'html.parser')
    
    # Find all quote containers
    quotes = soup.find_all('div', class_='quote')
    
    for q in quotes:
        # Extract text, author, and tags
        text = q.find('span', class_='text').text
        author = q.find('small', class_='author').text
        tags = [tag.text for tag in q.find_all('a', class_='tag')]
        
        # Store as a dictionary
        all_quotes.append({
            'Author': author,
            'Quote': text,
            'Tags': ", ".join(tags)
        })

    # --- PAGINATION LOGIC ---
    # Look for the "Next" button at the bottom of the page
    next_btn = soup.find('li', class_='next')
    
    if next_btn:
        # Construct the URL for the next page
        relative_link = next_btn.find('a')['href']
        current_url = base_url + relative_link
        page_count += 1
        
        # Polite delay to avoid getting banned
        time.sleep(1)
    else:
        # No more pages left
        print("\n[Done] Reached the end of the website.")
        current_url = None

# --- EXPORTING THE DATA ---
if all_quotes:
    # Convert our list of dictionaries into a Pandas DataFrame
    df = pd.DataFrame(all_quotes)
    
    # Save to CSV with 'utf-8-sig' to fix character encoding errors (Page 8 error)
    filename = 'final_quotes.csv'
    df.to_csv(filename, index=False, encoding='utf-8-sig')
    
    print("-" * 30)
    print(f"SUCCESS: {len(all_quotes)} quotes saved to {filename}")
    print("-" * 30)
else:
    print("No data was collected.")