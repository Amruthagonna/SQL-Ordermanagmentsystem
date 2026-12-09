
import operations

while True:
    print("\n===== ECOMMERCE ORDER MANAGEMENT SYSTEM =====")
    print("1. Add Customer")
    print("2. View Customers")
    print("3. Update Customer")
    print("4. Delete Customer")
    print("5. Add Product")
    print("6. View Products")
    print("7. Add Order")
    print("8. View Orders")
    print("9. Add Order Item")
    print("10. View Order Items")
    print("11. Add Payment")
    print("12. View Payments")
    print("13. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        operations.add_customer()

    elif choice == "2":
        operations.view_customers()

    elif choice == "3":
        operations.update_customer()

    elif choice == "4":
        operations.delete_customer()

    elif choice == "5":
        operations.add_product()

    elif choice == "6":
        operations.view_products()

    elif choice == "7":
        operations.add_order()

    elif choice == "8":
        operations.view_orders()

    elif choice == "9":
        operations.add_order_item()

    elif choice == "10":
        operations.view_order_items()

    elif choice == "11":
        operations.add_payment()

    elif choice == "12":
        operations.view_payments()

    elif choice == "13":
        print("Thank you for using Ecommerce Order Management System!")
        break

    else:
        print("Invalid choice! Please try again.")
