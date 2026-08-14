# Yeamlak's Pizzeria — Pizza Ordering System

A Python-based pizza ordering system built with **Tkinter**. The application provides a simple graphical user interface (GUI) that allows customers to customize their pizza, select a payment method, and calculate their order total.

## Project Overview

This project was created to practice building a desktop GUI application using **Python and Tkinter**. The application focuses on creating an easy-to-use ordering experience while implementing user input, selections, calculations, and interactive buttons.

## Features

**Pizza Size Selection**

  * Small — $5.00
  * Medium — $7.00
  * Large — $10.00

**Pizza Toppings**

  * Cheese
  * Sausage
  * Pepperoni
  * Each topping costs $1.00

**Payment Method**

  * Cash
  * Check
  * Visa
  * MasterCard
  * American Express

**Automatic Order Calculation**

  * Pizza price
  * Topping costs
  * 10% Minnesota tax
  * Final order total

**Customer Order Summary**

  * Displays the customer's name
  * Displays the final order total
  * Displays the randomly generated order number

**Reset Function**

  * Clears the customer's information
  * Resets pizza selections
  * Resets payment method
  * Generates a new order number

**Quit Function**

  * Closes the application

## Technologies Used

* **Python 3**
* **Tkinter**
* **Random module**

## User Interface

The application uses Tkinter to create a desktop-based graphical interface with:

* Labels
* Entry fields
* Radio buttons
* Checkboxes
* Listboxes
* Buttons

The interface is designed to provide a straightforward pizza-ordering experience while keeping the different ordering options organized.

### Prerequisites

Make sure you have **Python 3** installed on your computer.

You can check your Python installation by running:

```bash
python --version
```

### Installation

1. Clone the repository:

```bash
git clone https://github.com/YeamlakGetenet/pizza-ordering-system.git
```

2. Navigate to the project folder:

```bash
cd pizza-ordering-system
```

3. Run the application:

```bash
python pizza_ordering.py
```

> **Note:** The filename may be different depending on how the project is saved in the repository.

## Project Structure

```text
pizza-ordering-system/
│
├── pizza_ordering.py
└── README.md
```

## How the Pricing Works

The application calculates the order total using the selected pizza size and toppings.

| Pizza Size |  Price |
| ---------- | -----: |
| Small      |  $5.00 |
| Medium     |  $7.00 |
| Large      | $10.00 |

Each selected topping adds **$1.00** to the order.

A **10% Minnesota tax** is then applied to the pizza and topping subtotal.

### Example

A Medium pizza with Cheese and Pepperoni:

```text
Pizza:        $7.00
Toppings:     $2.00
Tax (10%):    $0.90
-------------------
Total:        $9.90
```

## Learning Objectives

Through this project, I practiced:

* Creating graphical user interfaces with Tkinter
* Working with Python functions
* Handling user input
* Using variables and conditional statements
* Performing calculations
* Using dictionaries for pricing
* Working with Tkinter widgets
* Connecting buttons to functions
* Generating random order numbers
* Structuring a Python GUI application

## Future Improvements

Potential improvements for future versions include:

* Add pizza quantity selection
* Add additional pizza types
* Add customizable topping prices
* Add a more modern UI design
* Add order history
* Add receipt generation
* Add image/icon support
* Add data persistence for saved orders

## Author

**Yeamlak Getenet**

University of Minnesota — Computer Science

Interested in **UX Engineering, UI/UX Design, Product Design, and Creative Technology**.

## 📄 License

This project was created for educational and portfolio purposes.
