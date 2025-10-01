from js import document
from pyscript import when

menu_items = {
    "Bibimbap": 305.00,
    "Tteokboki": 220.00,
    "Japchae": 350.00,
    "Hwachae": 245.00,
    "Soju": 135.00
}
tax_rate = 0.09

@when("click", "#createOrderBtn")
def generate_order(event=None):
    output = document.getElementById("output")
    output.innerHTML = ""  

    # Customer details
    name = document.getElementById("name").value.strip()
    address = document.getElementById("address").value.strip()
    contact = document.getElementById("contact").value.strip()

    # Selected items
    selected_items = []
    subtotal = 0
    for item, price in menu_items.items():
        checkbox = document.getElementById(item)
        if checkbox and checkbox.checked:
            selected_items.append(f"{item} - ₱{price:.2f}")
            subtotal += price

    # Compute total
    tax = subtotal * tax_rate
    total = subtotal + tax

    # Show summary
    order_summary = f"""
    <h4>Order Summary</h4>
    <p><strong>Name:</strong> {name}</p>
    <p><strong>Address:</strong> {address}</p>
    <p><strong>Contact:</strong> {contact}</p>
    <p><strong>Items Ordered:</strong><br>{'<br>'.join(selected_items) if selected_items else "No items selected"}</p>
    <p><strong>Subtotal:</strong> ₱{subtotal:.2f}</p>
    <p><strong>Tax (9%):</strong> ₱{tax:.2f}</p>
    <p><strong>Total:</strong> ₱{total:.2f}</p>
    """

    output.innerHTML = order_summary
