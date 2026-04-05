# Task1:
from pathlib import Path
#writing the file
# Always start from a known folder next to this file
# base = Path(__file__).parent
# data_dir = base / "MyFiles"
# data_dir.mkdir(exist_ok=True) # creating a directory if it doesn't exist here it's not necessary
file_name = "python_notes.txt"
# Write a new text file (w = write/overwrite)
with open(file_name, 'w', encoding="utf-8") as file:
    file.write("Topic 1: Variables store data. Python is dynamically typed.\n")
    file.write("Topic 2: Lists are ordered and mutable.\n")
    file.write("Topic 3: Dictionaries store key-value pairs.\n")
    file.write("Topic 4: Loops automate repetitive tasks.\n")
    file.write("Topic 5: Exception handling prevents crashes.\n")
print("File written successfully:", file_name)
# Appending additional lines
with open(file_name, 'a', encoding="utf-8") as file:
    file.write("Topic 6: Functions help reuse code.\n")
    file.write("Topic 7: Modules allow code organization.\n")
print("Lines appended successfully.")
#reading the file
# Reading file and printing numbered lines
with open(file_name, 'r', encoding="utf-8") as file:
    lines = file.read()
    print(lines)
print("\nFile Contents:\n")

for index, line in enumerate(lines, start=1):
    print(f"{index}. {line.strip()}")

# Counting lines
total_lines = len(lines)
print(f"\nTotal number of lines: {total_lines}")

#searching input from user
keyword = input("Enter a keyword to search: ").lower()
matches = [line.strip() for line in lines if keyword in line.lower()]
if matches:
    print("\nMatching lines:")
    for match in matches:
        print(match)
else:
    print("No matching lines found.")

# Task2:
import requests
BASE_URL = "https://dummyjson.com/products"
# fetching data from API(Show product list (GET all))
print("\nFetching  Products...\n")
response_all = requests.get(f"{BASE_URL}?limit=20")
data = response_all.json()
products = data["products"]
# Printing table
print(f"{'ID':<4} | {'Title':<30} | {'Category':<15} | {'Price':<10} | {'Rating'}")
print("-" * 80)
# Printing product 
for p in products:
    print(f"{p['id']:<4} | {p['title'][:30]:<30} | {p['category']:<15} | ${p['price']:<9} | {p['rating']}")
# sortind and filtering data
print("\nFiltered (rating ≥ 4.5) & Sorted by Price Desc\n")
filtered = [p for p in products if p["rating"] >= 4.5]
filtered_sorted = sorted(filtered, key=lambda x: x["price"], reverse=True)
for item in filtered_sorted:
    print(f"{item['title']} | Price: ${item['price']} | Rating: {item['rating']}")

# search by category
print("\nLaptops Category\n")
search_category = requests.get(f"{BASE_URL}/category/laptops")
laptops = search_category.json()["products"]
for laptop in laptops:
    print(f"{laptop['title']} - ${laptop['price']}")
#posting data to API(Create a new product (POST))
print("\n POST Request...\n")
new_product = {
    "title": "My Custom Product",
    "price": 999,
    "category": "electronics",
    "description": "A product I created via API"
}
response = requests.post(f"{BASE_URL}/add", json=new_product)
print("Response from server:")
print(response.json())

#Task3:
import requests
#  Guarded Calculator
def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Error: Cannot divide by zero"
    except TypeError:
        return "Error: Invalid input types"

print("Guarded Calculator")
print(safe_divide(10, 2))
print(safe_divide(10, 0))
print(safe_divide("ten", 2))

#  File Reading
def read_file_safe(filename):
    try:
        with open(filename, 'r', encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
    finally:
        print("File operation attempt complete.")
print("\nFile Read")
# Existing file
content = read_file_safe("python_notes.txt")
if content:
    print(content)
# Non-existing file
read_file_safe("ghost_file.txt")
# Calling API
BASE_URL = "https://dummyjson.com/products"
print("\nPart C — API Calls")
# GET request
try:
    response = requests.get(f"{BASE_URL}?limit=5", timeout=5)
    response.raise_for_status()
    data = response.json()

    print("\nSample Products:")
    for p in data.get("products", []):
        print(f"{p['title']} - ${p['price']}")

except requests.exceptions.ConnectionError:
    print("Connection failed. Please check your internet.")
except requests.exceptions.Timeout:
    print("Request timed out. Try again later.")
except Exception as e:
    print("Error:", e)

# POST request
try:
    new_product = {
        "title": "My Custom Product",
        "price": 999,
        "category": "electronics",
        "description": "A product I created via API"
    }
    response = requests.post(f"{BASE_URL}/add", json=new_product, timeout=5)
    response.raise_for_status()

    print("\nPOST Response:")
    print(response.json())
except requests.exceptions.ConnectionError:
    print("Connection failed. Please check your internet.")
except requests.exceptions.Timeout:
    print("Request timed out. Try again later.")
except Exception as e:
    print("Error:", e)

# Input Validation

print("\nProduct Lookup")
while True:
    user_input = input("\nEnter a product ID (1–100) or 'quit': ")

    if user_input.lower() == "quit":
        print("Exiting program.")
        break

    # Validate input
    if not user_input.isdigit():
        print("Invalid input. Please enter a number between 1 and 100.")
        continue

    product_id = int(user_input)

    if product_id < 1 or product_id > 100:
        print("Invalid range. Enter a number between 1 and 100.")
        continue

    # API call
    try:
        response = requests.get(f"{BASE_URL}/{product_id}", timeout=5)

        if response.status_code == 404:
            print("Product not found.")
        elif response.status_code == 200:
            product = response.json()
            print(f"Title: {product['title']}, Price: ${product['price']}")
        else:
            print(f"Unexpected status code: {response.status_code}")

    except requests.exceptions.ConnectionError:
        print("Connection failed. Please check your internet.")
    except requests.exceptions.Timeout:
        print("Request timed out. Try again later.")
    except Exception as e:
        print("Error:", e)
        
        
#Task4: 
from datetime import datetime
LOG_FILE = "error_log.txt"

# Logger Function

def log_error(function_name, error_type, message):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = f"[{timestamp}] ERROR in {function_name}: {error_type} — {message}\n"
    
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(log_entry)

# Error while connecting to API

def fetch_products():
    try:
        # Invalid URL to force connection error
        requests.get("https://this-host-does-not-exist-xyz.com/api", timeout=5)
    except requests.exceptions.ConnectionError as e:
        log_error("fetch_products", "ConnectionError", str(e))
        print("ConnectionError logged.")

#HTTP Error trigger
def lookup_product(product_id):
    try:
        url = f"https://dummyjson.com/products/{product_id}"
        response = requests.get(url, timeout=5)

        # Checking HTTP response 
        if response.status_code != 200:
            log_error(
                "lookup_product",
                "HTTPError",
                f"{response.status_code} Not Found for product ID {product_id}"
            )
            print("HTTP error logged.")
        else:
            data = response.json()
            print(f"Product: {data['title']} - ${data['price']}")

    except Exception as e:
        # Catch unexpected errors
        log_error("lookup_product", "Exception", str(e))
        print("Unexpected error logged.")

fetch_products()        # Should log ConnectionError
lookup_product(999)     # Should log HTTP 404

# Displaying Log File Content
print("\n--- Error Log Contents ---\n")

try:
    with open(LOG_FILE, "r", encoding="utf-8") as f:
        print(f.read())
except FileNotFoundError:
    print("No log file found.")