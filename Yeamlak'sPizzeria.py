from tkinter import *
import random

def Close():  # Close event
    frmOrder.destroy()  # Remove form from memory and close application

def Reset():  # Reset form event
    entCustName.delete(0, END)  # Clear Entry widget
    lblCustCopy["text"] = ""  # Set Label text property to an empty string
    pizzaSize.set("Small")  # Reset pizza size
    cheese.set(0)  # Reset toppings
    sausage.set(0)  # Reset toppings
    pepperoni.set(0)  # Reset toppings
    paymentMethod.select_set(0)  # Reset payment method to default (cash)
    lblOrderNum["text"] = f"Order #: {random.randint(1000, 2000)}"  # Reset order number
    lblPizzaPrice["text"] = "Price/pizza ="
    lblToppingsPrice["text"] = "Toppings price ="
    lblTax["text"] = "MN Tax 10% ="
    lblTotalCost["text"] = "Pizza Total ="

    entCustName.focus()  #Set cursor position

def Process():
    strCustName = entCustName.get()
    
    #Calculation of pizza cost
    sizeCost = {"Small": 5, "Medium": 7, "Large": 10}
    toppingCost = 1  # Each topping will cost $1
    
    totalCost = sizeCost[pizzaSize.get()]
    toppingsCost = 0
    if cheese.get():
        toppingsCost += toppingCost
    if sausage.get():
        toppingsCost += toppingCost
    if pepperoni.get():
        toppingsCost += toppingCost
    
    tax = (totalCost + toppingsCost) * 0.1
    totalCost += toppingsCost + tax
    
    lblPizzaPrice["text"] = f"Price/pizza = ${sizeCost[pizzaSize.get()]:.2f}"
    lblToppingsPrice["text"] = f"Toppings price = ${toppingsCost:.2f}"
    lblTax["text"] = f"MN Tax 10% = ${tax:.2f}"
    lblTotalCost["text"] = f"Pizza Total = ${totalCost:.2f}"
    
    lblCustCopy["text"] = (
        f"Customer: {strCustName}\n"
        f"Order Total: ${totalCost:.2f}\n"
        f"{lblOrderNum['text']}"
    )

# The creation of the main window
frmOrder = Tk()
frmOrder.configure(width=800, height=600, bg="olive")
frmOrder.title("Pizza Order Form (Developed by Yeamlak Getenet)")

# Labels
lblCoName = Label(frmOrder, text="Welcome to Yeamlak's Pizzeria!!", font="Arial 16 bold", bg="olive", fg="black")
lblCoName.place(x=250, y=10)

lblCustName = Label(frmOrder, text="Customer Name:", font="Arial 14 bold", bg="olive", fg="black")
lblCustName.place(x=100, y=50)

entCustName = Entry(frmOrder, font="Arial 14", bg="darkkhaki", fg="black", width=30)
entCustName.place(x=260, y=50)

lblOrderNum = Label(frmOrder, text=f"Order #: {random.randint(1000, 2000)}", font="Arial 14", bg="olive", fg="black")
lblOrderNum.place(x=600, y=50)

lblCustCopy = Label(frmOrder, text="", font="Arial 14 bold", bg="olive", fg="darkkhaki")
lblCustCopy.place(x=260, y=300)

# Pizza size radio buttons
pizzaSize = StringVar(value="Small")
lblPizzaSize = Label(frmOrder, text="Pizza Size", font="Arial 14 bold", bg="olive", fg="black")
lblPizzaSize.place(x=100, y=100)

rbSmall = Radiobutton(frmOrder, text="Small", variable=pizzaSize, value="Small", font="Arial 14", bg="olive", fg="black")
rbSmall.place(x=100, y=130)
rbMedium = Radiobutton(frmOrder, text="Medium", variable=pizzaSize, value="Medium", font="Arial 14", bg="olive", fg="black")
rbMedium.place(x=100, y=160)
rbLarge = Radiobutton(frmOrder, text="Large", variable=pizzaSize, value="Large", font="Arial 14", bg="olive", fg="black")
rbLarge.place(x=100, y=190)

# Pizza toppings check buttons
cheese = IntVar()
sausage = IntVar()
pepperoni = IntVar()

lblToppings = Label(frmOrder, text="Pizza Toppings", font="Arial 14 bold", bg="olive", fg="black")
lblToppings.place(x=300, y=100)
cbCheese = Checkbutton(frmOrder, text="Cheese", variable=cheese, font="Arial 14", bg="olive", fg="black")
cbCheese.place(x=300, y=130)
cbSausage = Checkbutton(frmOrder, text="Sausage", variable=sausage, font="Arial 14", bg="olive", fg="black")
cbSausage.place(x=300, y=160)
cbPepperoni = Checkbutton(frmOrder, text="Pepperoni", variable=pepperoni, font="Arial 14", bg="olive", fg="black")
cbPepperoni.place(x=300, y=190)

# Payment method listbox
lblPaymentMethod = Label(frmOrder, text="Payment Method", font="Arial 14 bold", bg="olive", fg="black")
lblPaymentMethod.place(x=500, y=100)
paymentMethod = Listbox(frmOrder, font="Arial 14", bg="darkkhaki", fg="black", height=5)
paymentMethod.insert(1, "Cash")
paymentMethod.insert(2, "Check")
paymentMethod.insert(3, "Visa")
paymentMethod.insert(4, "MasterCard")
paymentMethod.insert(5, "American Express")
paymentMethod.place(x=500, y=130)
paymentMethod.select_set(0)  # Default to "Cash"

# Labels made for costs
lblPizzaPrice = Label(frmOrder, text="Price/pizza =", font="Arial 14", bg="olive", fg="black")
lblPizzaPrice.place(x=100, y=400)
lblTax = Label(frmOrder, text="MN Tax 10% =", font="Arial 14", bg="olive", fg="black")
lblTax.place(x=100, y=430)
lblTotalCost = Label(frmOrder, text="Pizza Total =", font="Arial 14", bg="olive", fg="black")
lblTotalCost.place(x=100, y=460)
lblToppingsPrice = Label(frmOrder, text="Toppings price =", font="Arial 14", bg="olive", fg="black")
lblToppingsPrice.place(x=300, y=400)

# Buttons
btnProcess = Button(frmOrder, text="Process", font="Arial 14", bg="olive", fg="black", width=8, command=Process)
btnProcess.place(x=450, y=500)

btnReset = Button(frmOrder, text="Reset", font="Arial 14", bg="olive", fg="black", width=8, command=Reset)
btnReset.place(x=550, y=500)

btnClose = Button(frmOrder, text="Quit", font="Arial 14", bg="olive", fg="black", width=8, command=Close)
btnClose.place(x=650, y=500)

entCustName.focus()  # Set cursor position
frmOrder.mainloop()
