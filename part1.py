#function returns numbers to represent datetime format
import datetime



#reads ManufacturerList.txt
manufacturer_data = {}
file = open('ManufacturerList.txt', 'r')
for line in file:
    parts = line.strip().split(',')
    manufacturer_data[parts[0]] = parts[1:]
file.close()

#reads PriceList.txt
price_data = {}
file = open('PriceList.txt', 'r')
for line in file:
    parts = line.strip().split(',')
    price_data[parts[0]] = parts[1:]
file.close()

#reads ServiceDatesList.txt
service_data = {}
file = open('ServiceDatesList.txt', 'r')
for line in file:
    parts = line.strip().split(',')
    service_data[parts[0]] = parts[1:]
file.close()


#combines data into one inventory dictionary, checks for damaged items, puts into catagories etc
inventory = {}
for item_id, details in manufacturer_data.items():
    manufacturer = details[0] if len(details) > 0 else "Unknown"
    item_type = details[1] if len(details) > 1 else "Unknown"
    damaged = "Damaged" if len(details) > 2 and details[2].strip().lower() == "damaged" else ""
    price = price_data.get(item_id, ['0'])[0]
    service_date = service_data.get(item_id, [''])[0]
    inventory[item_id] = [manufacturer, item_type, price, service_date, damaged]

#sorts and formats functions
def get_manufacturer(item): return inventory[item][0]
def get_item_id(item): return item[0]
def get_service_date(item):
    try:
        return datetime.datetime.strptime(item[3], "%m/%d/%Y") if item[3] else datetime.datetime.max
    except ValueError:
        return datetime.datetime.max
def get_price(item): return float(item[2]) if item[2].replace('.', '', 1).isdigit() else 0.0

#opens full inventory txt file
file = open('FullInventory.txt', 'w')
for item_id in sorted(inventory, key=get_manufacturer):
    file.write(f"{item_id},{','.join(inventory[item_id])}\n")
file.close()

#functions writes each file by type
types = {}
for item_id, details in inventory.items():
    types.setdefault(details[1], []).append([item_id] + details)
for item_type, items in types.items():
    file = open(f'{item_type}Inventory.txt', 'w')
    for item in sorted(items, key=get_item_id):
        file.write(f"{','.join(item)}\n")
    file.close()

#writes pastservdateinv txt file
current_date = datetime.datetime.today()
past_service = [([item_id] + details) for item_id, details in inventory.items()
                if details[3] and details[3] != "" and datetime.datetime.strptime(details[3], "%m/%d/%Y") < current_date]
past_service.sort(key=get_service_date)
file = open('PastServiceDateInventory.txt', 'w')
for item in past_service:
    file.write(f"{','.join(item)}\n")
file.close()

#writes damagedinv txt file
damaged = [([item_id] + details) for item_id, details in inventory.items() if details[4] == "Damaged"]
damaged.sort(key=get_price, reverse=True)
file = open('DamagedInventory.txt', 'w')
for item in damaged:
    file.write(f"{','.join(item)}\n")
file.close()

