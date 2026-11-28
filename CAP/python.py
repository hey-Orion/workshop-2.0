here are the codes each one of these needed code 

def average(nums):
    if not nums:
        return 0 
    return sum(nums) / len(nums)


completed_ids = [order["id"] for order in orders if order["status"] == "completed"]


amounts_by_id = {order["id"]: order["amount"] for order in orders}


from collections import Counter 

counts_dict = {}
for order in orders:
    status = order["status"]
    counts_dict[status] = counts_dict.get(status, 0) + 1 

counts_counter = Counter(order["status"] for order in orders)


sorted_orders = sorted(orders, key=lambda order: order["amount"], reverse=True)


from collections import defaultdict 

orders_by_customer = defaultdict(list)
for order in orders:
    orders_by_customer[order["customer_id"]].append(order)


import json 

with open("orders.json", "r", encoding="utf-8") as f:
    data = json.load(f)

with open("out.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2)


import csv

rows = []
with open("orders.csv", "r", encoding="utf-8", newline="") as f:
    reader = csv.DictReader(f)
    for row in reader:
        row["amount"] = float(row["amount"])
        rows.append(row)

    
def safe_fload(value):
    try:
        return float(value)
    except (ValueError, TypeError):
        return None 


tickers = ["AAPL", "MSFT"]
closes = [190.5, 420.2]

price_map = dict(zip(tickers, closes))

for idx, ticker in enumerate(tickers):
    print(f"{idx}: {ticker}")


def read_batches(items, size):
    if size <= 0:
        raise ValueError()
    for i in range(0, len(item), size):
        yield item[i : i + size]


from dataclasses import dataclass 

@dataclass
class Order:
    id: int | str 
    amount: float
    status: str = "pending"

    def is_large(self) -> bool:
        return self.amount > 100 


from functools import wraps #

def retry(max_attempts):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)
                except Exception:
                    if attempt == max_attempts:
                        raise

        return wrapper

    return decorator


deduped_by_id = {}
for order in orders:
    deduped_by_id.pop(order["id"], None)
    deduped_by_id[order["id"]] = order

deduped_orders = list(deduped_by_id())


here are qs

Why is def add(item, bucket=[]) a bug, and what's the fix?

dont know the answer

Why would you use a generator instead of a list when processing a large file?

dont know the answer