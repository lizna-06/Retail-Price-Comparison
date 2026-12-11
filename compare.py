import sys
import csv
def load_data(file): #read csv file and return data as list of lists
    data=[]
    try:
        with open(file, newline="", encoding="utf-8") as f:
            for row in csv.DictReader(f):
                row["price"]=float(row["price"]) #converts string to float
                data.append(row)
    except FileNotFoundError:
        print("File not found, sorry")
    except ValueError:
        print("File has Invalid price")
    return data

#grouping prices by products
def grouping(data):
    grouped={} #empty dictionary
    for row in data:
        product=row["product"].strip().lower() #removal of whitespace and convertion to lowercase
        grouped.setdefault(product, {})[row["store name"]]=row["price"]
    return grouped

#price comparison of products
def comparison(grouped):
    print("=======================PRICE COMPARISON=======================")
    print(f"{'Product':<12}{'Cheapest Store':<17}{'Price':<10}{'Highest Price':<15}{'Save %':<8}")
    for product,store in grouped.items():
        cheapest_store= min(store, key=store.get)
        highest_price= max(store.values())
        lowest_price= store[cheapest_store]
        saving=((highest_price-lowest_price)/highest_price)*100
        print(f"{product:<12}{cheapest_store:<17}{lowest_price:<10}{highest_price:<15}{saving:<8.2f}")
    print("==============================================================")
        
#main function to run the program
def main():
    data=load_data("grocery.csv")
    if not data: #checks if data is missing
        return
    grouped=grouping(data)
    while True:
        print("=======================================")
        print("1. Compare the prices of products")
        print("2. Search for a product")
        print("3.Exit")
        print("=======================================")
        ch=input("Enter your choice: ")
        if ch=="1":
            comparison(grouped)
        elif ch=="2":
            p=input("Enter the Product name: ").strip().lower()
            print("\n=============RESULTS================")
            if p in grouped:
                for store, price in grouped[p].items():
                    print(store,":", price,"Rs")
                cheap= min(grouped[p], key=grouped[p].get)
                print("Cheapest: ", cheap,":", grouped[p][cheap],"Rs")
            else:
                print("Product not found")
            print("=======================================")
        elif ch=="3":
            print("======================================")
            print("Thanks for stopping by !")
            print("======================================")
            break
            sys.exit()
        else:
            print("Invalid choice, please try again")
main()