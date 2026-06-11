import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

DRINK_MENU = {
"P1": {"name": "Phin Sữa Đá", "price": 35000},
"F1": {"name": "Freeze Trà Xanh", "price": 55000},
"T1": {"name": "Trà Sen Vàng", "price": 45000}
} 

current_order = [] 

def calculate_total(order):
    total = 0

    for item in order:
        code = item["code"]
        quantity = item["quantity"]

        price = DRINK_MENU[code]["price"]

        total += price * quantity

    return total

def view_menu(full_order):
    if not full_order:
        print("Menu rỗng")
    else:
        print("--- THỰC ĐƠN HIGHLANDS COFFEE ---")
        for code in DRINK_MENU:  
            item = DRINK_MENU[code]   
            print(f"[{code}] - {item['name']} - {item['price']:,} VNĐ")

def add_to_order(order):
    print("--- THÊM MÓN VÀO GIỎ ---")

    drink_code = input("Nhập mã đồ uống: ").strip().upper()

    if drink_code not in DRINK_MENU:
        print("Mã đồ uống không hợp lệ, vui lòng kiểm tra lại thực đơn!")
        logging.warning(f"ItemNotFoundError - Code: {drink_code}")
        return

    try:
        quantity = int(input("Nhập số lượng: "))
    except ValueError:
        print("Vui lòng nhập số lượng là một số nguyên!")
        logging.error("ValueError - Invalid quantity input")
        return

    if quantity <= 0:
        print("Số lượng phải lớn hơn 0!")
        logging.warning(f"InvalidQuantityError - Quantity: {quantity}")
        return

    order.append({
        "code": drink_code,
        "quantity": quantity
    })

    logging.info(f"Added {quantity} of {drink_code} to order")

    print(f"Đã thêm {quantity} x {DRINK_MENU[drink_code]['name']} vào giỏ hàng.")

def view_cart(current_order):
    if not current_order:
        print("Giỏ hàng trống, vui lòng chọn món ở chức năng 2")
        return

    print("--- GIỎ HÀNG HIỆN TẠI ---")
    print(f"{'Mã SP':<8} | {'Tên đồ uống':<15} | {'Đơn giá':<8} | {'Số lượng':<10} | {'Thành tiền':<10}")
    print("-" * 64)

    for item in current_order:
        code = item["code"]
        quantity = item["quantity"]

        name = DRINK_MENU[code]["name"]
        price = DRINK_MENU[code]["price"]

        subtotal = price * quantity

        print(f"{code:<8} | {name:<15} | {price:<8,} | {quantity:<10} | {subtotal:<10,}VNĐ ")

    total = calculate_total(current_order)

    print("-" * 64)
    print(f"Tổng tiền cần thanh toán: {total:,} VNĐ")

def checkout(current_order):
    if not current_order:
        print("Giỏ hàng trống, vui lòng chọn món (Chức năng 2).")
        return

    total = calculate_total(current_order)
    print("--- THANH TOÁN ---")
    print(f"Tổng tiền cần thanh toán: {total:,} VNĐ")

    confirm = input(f"Xác nhận thanh toán {total:,} VNĐ? (y/n): ").lower()

    if confirm == "y":
        print("Thanh toán thành công.")

        logging.info("Checkout successful")

        current_order.clear()

        print("Giỏ hàng đã được làm trống.")

    elif confirm == "n":
        print("Đã hủy thao tác thanh toán. Quay lại menu chính.")

    else:
        print("Lựa chọn không hợp lệ. Thanh toán đã bị hủy.")

def main():
    while True:
        print(""" 

========== HIGHLANDS MINI POS ==========
1. Xem thực đơn
2. Thêm món vào giỏ
3. Xem giỏ hàng & Tính tổng tiền
4. Thanh toán & Xóa giỏ hàng
5. Thoát ca làm việc
========================================
 """)
        choice = input("Chọn chức năng (1-5): ")
        if choice == "1":
            view_menu(DRINK_MENU)
        elif choice == "2":
            add_to_order(current_order)
        elif choice == "3":
            view_cart(current_order)
        elif choice == "4":
            checkout(current_order)
        elif choice == "5":
            logging.info("Cashier logged out. System shutdown.")
            print("Đã thoát ca làm việc. Hẹn gặp lại!")
            break
        else:
            print("Lựa chọn không hợp lệ")

if __name__ == "__main__":
    main()