#!/usr/bin/env python3
import datetime
import sys
from collections import defaultdict

class Inventory:
    def __init__(self):
        self.inventory = {}
        self.manufacturers = set()
        self.types = set()
        self.today = datetime.datetime.today()
        self._load_data()
        self._export_reports()

    def _load_data(self):
        manufacturer_data = {}
        try:
            with open('ManufacturerList.txt', 'r') as f:
                for line in f:
                    parts = line.strip().split(',')
                    if not parts or len(parts) < 2:
                        continue
                    item_id = parts[0]
                    manufacturer = parts[1]
                    item_type = parts[2] if len(parts) > 2 else ""
                    damaged_flag = parts[3] if len(parts) > 3 else ""
                    manufacturer_data[item_id] = [manufacturer, item_type, damaged_flag]
        except FileNotFoundError:
            print("Error: ManufacturerList.txt not found.")
            sys.exit(1)

        price_data = {}
        try:
            with open('PriceList.txt', 'r') as f:
                for line in f:
                    parts = line.strip().split(',')
                    if parts:
                        price_data[parts[0]] = parts[1]
        except FileNotFoundError:
            print("Error: PriceList.txt not found.")
            sys.exit(1)

        service_data = {}
        try:
            with open('ServiceDatesList.txt', 'r') as f:
                for line in f:
                    parts = line.strip().split(',')
                    if parts:
                        service_data[parts[0]] = parts[1]
        except FileNotFoundError:
            print("Error: ServiceDatesList.txt not found.")
            sys.exit(1)

        for item_id, mdata in manufacturer_data.items():
            manufacturer, item_type, damaged_flag = mdata
            price_str = price_data.get(item_id, "0")
            service_date_str = service_data.get(item_id, "")
            self.inventory[item_id] = [manufacturer, item_type, price_str, service_date_str, damaged_flag]
            self.manufacturers.add(manufacturer)
            self.types.add(item_type)

    def _parse_date(self, date_str):
        if not date_str:
            return datetime.datetime.max
        try:
            return datetime.datetime.strptime(date_str, "%m/%d/%Y")
        except ValueError:
            return datetime.datetime.max

    def _is_valid_item(self, record):
        damaged_flag = record[5].strip().lower() == "damaged"
        service_date = self._parse_date(record[4])
        return (not damaged_flag) and (service_date >= self.today)

    def _export_reports(self):
        with open('FullInventory.txt', 'w') as f:
            for item_id in sorted(self.inventory, key=lambda i: self.inventory[i][0]):
                f.write(item_id + ',' + ','.join(self.inventory[item_id]) + '\n')

        by_type = defaultdict(list)
        for item_id, details in self.inventory.items():
            by_type[details[1]].append([item_id] + details)

        for t, items in by_type.items():
            with open(f"{t}Inventory.txt", 'w') as f:
                for rec in sorted(items, key=lambda r: r[0]):
                    f.write(','.join(rec) + '\n')

        past = []
        for item_id, details in self.inventory.items():
            rec = [item_id] + details
            if details[3] and self._parse_date(details[3]) < self.today:
                past.append(rec)
        past.sort(key=lambda r: self._parse_date(r[4]))
        with open('PastServiceDateInventory.txt', 'w') as f:
            for rec in past:
                f.write(','.join(rec) + '\n')

        damaged = []
        for item_id, details in self.inventory.items():
            rec = [item_id] + details
            if details[4].strip().lower() == "damaged":
                damaged.append(rec)
        damaged.sort(key=lambda r: float(r[3]), reverse=True)
        with open('DamagedInventory.txt', 'w') as f:
            for rec in damaged:
                f.write(','.join(rec) + '\n')

    def interactive_loop(self):
        print("Inventory query: enter any phrase containing one manufacturer and one item type.")
        print("Type 'q' to quit.")
        while True:
            user_input = input(">> ").strip()
            if user_input.lower() == 'q':
                print("Goodbye!")
                break
            self._handle_query(user_input)

    def _handle_query(self, query):
        q_lower = query.lower()
        found_manufs = [m for m in self.manufacturers if m.lower() in q_lower]
        found_types = [t for t in self.types if t.lower() in q_lower]
        if len(found_manufs) != 1 or len(found_types) != 1:
            print("No such item in inventory")
            return
        manuf = found_manufs[0]
        typ = found_types[0]
        candidates = []
        for item_id, details in self.inventory.items():
            rec = [item_id] + details
            if details[0] == manuf and details[1] == typ and self._is_valid_item(rec):
                candidates.append(rec)
        if not candidates:
            print("No such item in inventory")
            return
        best = max(candidates, key=lambda r: float(r[3]))
        print(f"Your item is: {best[0]}, {best[1]}, {best[2]}, ${best[3]}")
        base_price = float(best[3])
        alts = []
        for item_id, details in self.inventory.items():
            rec = [item_id] + details
            if details[1] == typ and details[0] != manuf and self._is_valid_item(rec):
                alts.append(rec)
        if alts:
            alt = min(alts, key=lambda r: abs(float(r[3]) - base_price))
            print(f"You may, also, consider: {alt[0]}, {alt[1]}, {alt[2]}, ${alt[3]}")

if __name__ == '__main__':
    inv = Inventory()
    inv.interactive_loop()
