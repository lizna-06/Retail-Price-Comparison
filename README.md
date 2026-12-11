RETAIL PRICE COMPARISON
A guide to the project files, requirements, and running the program.

PROJECT OVERVIEW:
A Python command-line program that compares grocery prices from different stores. It can show the cheapest store for each product or find prices for a product you search for.

PROJECT FILES:
compare.py — main program
grocery.csv — sample price data

REQUIREMENTS:
Python 3.10 or later. No additional libraries are required.

INPUT DATA:
The program reads a CSV file with these columns:
product,store name,price

The supplied grocery.csv contains sample prices for 8 products at 3 stores. Prices are displayed in rupees (Rs).

HOW TO RUN ?
1. Open a terminal or command prompt in the project folder.
2. Run the program:
 compare.py
3. Choose an option from the menu:
    1.compare the prices of products
    2.search for a product
    3.exit

To use a different CSV file, run:
python compare.py --data path/to/prices.csv

EXPECTED OUTPUT:
Choosing 1 displays each product’s cheapest store, lowest price, highest price, and percentage spread.
for example:
Product     Cheapest Store   Price     Highest Price  Save %  
milk        Store A          80.0      85.3           6.21    
bread       Store C          50.0      75.0           33.33   
rice        Store A          125.2     204.9          38.90   
sugar       Store B          70.0      80.5           13.04   
oil         Store B          257.9     300.0          14.03   
eggs        Store A          100.0     120.0          16.67   
flour       Store A          54.0      60.9           11.33   
lentils     Store C          158.8     200.0          20.60   

Choosing 2 asks for a product name and displays its prices by store and the cheapest store. For example, searching for milk shows:
Store A: Rs 80.00
Store B: Rs 85.30
Store C: Rs 82.00
Cheapest: Store A: Rs 80.00

Choosing 3 terminates the program and displays the message:
Thanks for stopping by !

IMPORTANT NOTES:
The program works offline and does not use a database.
It validates the CSV columns and price records before comparing them.
The sample prices are for demonstration and may not represent current store prices.
