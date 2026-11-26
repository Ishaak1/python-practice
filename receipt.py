
items = [{ "item": "Apples","quantity": "2 kg", "price": 4.00 }, { "item": "Bread", "quantity": "1 loaf", "price": 2.50 }, {"item": "Milk", "quantity": "1 liter", "price": 1.80}, {"item": "Eggs", "quantity": "12 pcs", "price": 3.20}]
store = "Dis-chem"
date = "22-Nov-2024"
invoice = "12345"
customer = "Ishaak Ali"

def receipt_heading(store, date, invoice_no, customer):

	heading = ""
	receipt_width = 80
	print("*" * receipt_width)
	invoice_word = " Invoice"
	invoice_width = len(invoice_word)
	store_width = len(store)
	heading_space = receipt_width - invoice_width - store_width
	
	if heading_space % 2 == 0:

		heading_space = int(heading_space / 2)
		heading += (" " * heading_space) + store + invoice_word + (" " * heading_space)

	else:

		heading_space_front = int((heading_space - 1) / 2)
		heading_space_back = heading_space_front + 1
		heading += (" " * heading_space_front) + store + invoice_word + (" " * heading_space_back)

	print(heading)
	print("*" * receipt_width)
	print()
	print("Date: " + date)
	print("Invoice No: " + invoice_no)
	print()
	print("Customer: " + customer)
	print()
	item_quantity_price()
	show_products_section(items)
	thank_you_message(store)


def item_quantity_price():
	
	sub_heading = ""
	receipt_width = 80
	print("-" * receipt_width)
	quantity_and_price_width = 20 
	item_quantity_space = receipt_width - len("item") - quantity_and_price_width
	sub_heading += "Item" + (" " * item_quantity_space) + "Quantity" + (" " * 5) + "Price"
	print(sub_heading)
	print("-" * receipt_width)

def show_products_section(produce):

	receipt_width = 80
	item_quantity_space = 60
	quantity_and_price_width = 13
	total = 0

	for index in range(len(produce)):
		
		product = produce[index]
		item = product["item"]
		quantity = product["quantity"]
		price = product["price"]
		length_of_item = len(item)
		length_of_price = str(price)
		length_of_quantity = len(quantity)
		item_till_quantity = item_quantity_space - length_of_item
		shortened_word = ""
		result = ""
		total += price

		if length_of_item > 20:

			for index in range(20):

				shortened_word += char

			shortened_word += "..."
			item = shortened_word

		length_of_word = len(item)
		item_quantity_spacing = item_quantity_space - length_of_word
		quantity_price_length = quantity_and_price_width - length_of_quantity
		result += item + (" " * item_quantity_spacing) + quantity + (" " * quantity_price_length) + "$ " + str(price)
		print(result)

	print("-" * receipt_width)
	width_of_subtotal_till_value = receipt_width - len("Subtotal:") - 7
	width_of_total_till_amount = receipt_width - len("Total:") - 7
	subtotal_row = "Subtotal:" + (" " * width_of_subtotal_till_value) + "$ " + str(total) 
	print(subtotal_row)
	tax = (5/100) * total
	tax_row = "tax (5%):" + (" " * width_of_subtotal_till_value) + "$ " + str(tax)
	print(tax_row)
	print("-" * receipt_width)
	total_row = "Total:" + (" " * width_of_total_till_amount) + "$ " + str(tax + total)
	print(total_row)
	print("-" * receipt_width)

def thank_you_message(store):

	print()
	receipt_width = 80
	message = (f"Thank you for shopping at {store}!")
	length = len(message)
	message1 = "Have a great day ahead!"
	length1 = len(message1)
	length_space = receipt_width - length
	length1_space = receipt_width - length1
	thank_you = ""
	great_day = ""

	if length_space % 2 == 0:

		equal_space = int(length_space / 2)
		thank_you += (" " * equal_space) + f"Thank you for shopping at {store}!" + (" " * equal_space)

	else:

		front = int((length_space - 1) / 2)
		back = front + 1
		thank_you += (" " * front) + f"Thank you for shopping at {store}!" + (" " * back)

	print(thank_you)
	front = int((length1_space - 1) / 2)
	back = front + 1
	great_day += (" " * front) + "Have a great day ahead!" + (" " * back)
	print(great_day)
	print("*" * receipt_width)


receipt_heading(store, date, invoice, customer)


