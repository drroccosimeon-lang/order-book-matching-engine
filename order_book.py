class Order:
def init(self, side, price, qty, order_id):
self.side = side        # "buy" or "sell"
self.price = price
self.qty = qty
self.id = order_id

def repr(self):
return f"{self.side.upper()} {self.price} x {self.qty} ({self.id})"

class OrderBook:
def init(self):
self.bids = {}   # price -> list of buy orders (FIFO)
self.asks = {}   # price -> list of sell orders (FIFO)
self.trades = [] # list of executed trades

def add_order(self, side, price, qty, order_id):
order = Order(side, price, qty, order_id)

if side == "buy":
self.match_buy(order)
else:
self.match_sell(order)

-----------------------------
MATCHING LOGIC
-----------------------------
def match_buy(self, order):
while order.qty > 0 and self.asks:
best_ask = min(self.asks.keys())
if order.price < best_ask:
break

ask_queue = self.asks[best_ask]
best_sell = ask_queue[0]

traded_qty = min(order.qty, best_sell.qty)
self.record_trade(best_ask, traded_qty, order.id, best_sell.id)

order.qty -= traded_qty
best_sell.qty -= traded_qty

if best_sell.qty == 0:
ask_queue.pop(0)
if not ask_queue:
del self.asks[best_ask]

if order.qty > 0:
self.bids.setdefault(order.price, []).append(order)

def match_sell(self, order):
while order.qty > 0 and self.bids:
best_bid = max(self.bids.keys())
if order.price > best_bid:
break

bid_queue = self.bids[best_bid]
best_buy = bid_queue[0]

traded_qty = min(order.qty, best_buy.qty)
self.record_trade(best_bid, traded_qty, best_buy.id, order.id)

order.qty -= traded_qty
best_buy.qty -= traded_qty

if best_buy.qty == 0:
bid_queue.pop(0)
if not bid_queue:
del self.bids[best_bid]

if order.qty > 0:
self.asks.setdefault(order.price, []).append(order)

-----------------------------
TRADE RECORDING
-----------------------------
def record_trade(self, price, qty, buyer, seller):
trade = {
"price": price,
"qty": qty,
"buyer": buyer,
"seller": seller
}
self.trades.append(trade)

-----------------------------
PRINTING
-----------------------------
def print_book(self):
print("\nORDER BOOK")
print("BIDS:")
for price in sorted(self.bids.keys(), reverse=True):
print(price, self.bids[price])

print("ASKS:")
for price in sorted(self.asks.keys()):
print(price, self.asks[price])

print("\nTRADES:")
for t in self.trades:
print(t)
