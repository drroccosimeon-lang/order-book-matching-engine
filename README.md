# order-book-matching-engine
A simplified exchange order book supporting limit orders, FIFO queues, partial fills, and trade generation.
# Order Book Matching Engine

A simplified exchange order book that supports limit orders, FIFO queues, partial fills, and trade generation.  
This project demonstrates how financial markets match buy and sell orders using price levels and time priority.

---

## Features

- Limit buy and sell orders  
- Price-level organisation  
- FIFO queues for fairness  
- Automatic trade matching  
- Partial and full fills  
- Removal of empty price levels  
- Clean separation between book state and matching logic  

---

## How It Works

### 1. Data Structures
The order book stores active orders in two dictionaries:

- **bids**: price → queue of buy orders  
- **asks**: price → queue of sell orders  

Each price level contains a FIFO queue (list) of orders.

### 2. Matching Logic
When a new order arrives:

- Buy orders match against the **lowest ask**
- Sell orders match against the **highest bid**

A trade occurs when prices cross (buy price ≥ sell price).

Quantities are reduced, trades are recorded, and fully filled orders are removed.

### 3. Trade Records
Each trade stores:

- price  
- quantity  
- buyer ID  
- seller ID  

---

## Example Usage

```python
book = OrderBook()

book.add_order("buy", 101, 5, "B1")
book.add_order("sell", 100, 3, "S1")
book.add_order("sell", 101, 2, "S2")

book.print_book()

