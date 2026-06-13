# Coffee Machine ☕

A command-line Python application that simulates a digital coffee vending machine. It handles resource tracking (water, milk, coffee beans), processes custom coin-based payments, calculates change, and alerts the user if resources run low.

## 📋 Table of Contents
- [Features](#features)
- [Menu & Pricing](#menu--pricing)
- [How to Play / Use](#how-to-play--use)
- [Secret Administrative Commands](#secret-administrative-commands)
- [Prerequisites](#prerequisites)
- [How to Run](#how-to-run)
- [File Structure](#file-structure)

---

## ✨ Features
- **Real-Time Resource Management:** Deducts water, milk, and coffee automatically with every drink brewed.
- **Dynamic Ingredient Verification:** Checks if enough raw materials exist *before* accepting money so users don't waste their time.
- **Coin Calculator:** Accepts quarters, dimes, nickels, and pennies, converting physical change into standard currency floats.
- **Change Calculation:** Accurately returns change or refunds the user if insufficient funds are provided.

---

## ☕ Menu & Pricing

| Drink | Water | Milk | Coffee | Cost |
| :--- | :--- | :--- | :--- | :--- |
| **Espresso** | 50ml | 0ml | 18g | $1.50 |
| **Latte** | 200ml | 150ml | 24g | $2.50 |
| **Cappuccino** | 250ml | 100ml | 24g | $3.00 |

---

## 🕹️ How to Play / Use

1. Run the script to open the shop.
2. The system prompts: `"What would you like?"`
3. Enter your choice: `espresso`, `latte`, or `cappuccino`.
4. If there are enough ingredients, the machine asks you to insert coins sequentially (Quarters, Dimes, Nickels, Pennies).
5. If payment is successful, your drink is dispensed along with any remaining change!

---

## 🛠️ Secret Administrative Commands
For maintenance staff, the machine responds to two secret phrases at the main prompt:
* `report` – Displays the current inventory levels of water, milk, coffee, and total revenue collected.
* `off` – Shuts down the system completely and toggles the machine loop off.

---

## 🚀 How to Run

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/Neha-reddy-c/Coffee-Machine.git](https://github.com/Neha-reddy-c/Coffee-Machine.git)

2. **Navigate to the project directory:**
   ```bash
   cd Coffee-Machine

3. **Run the program:**
   ```bash
   gpython main.py

