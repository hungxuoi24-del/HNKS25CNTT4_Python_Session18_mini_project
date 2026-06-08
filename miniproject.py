orders = [
    {'id': 'HD01', 'name': 'Dai ly Hoang Long', 'price': 45000000, 'status': 'Paid'},
    {'id': 'HD02', 'name': 'Tap hoa Minh Thu', 'price': 15000000, 'status': 'Unpaid'}
]

# CHỨC NĂNG 1: HIỂN THỊ THÔNG TIN
def show_orders():
    if not orders:
        print("Hệ thống hiện chưa có đơn hàng nào!")
    else:
        print()
        print("--- DANH SÁCH ĐƠN HÀNG ĐẠI LÝ ---")
        print(f"{'MÃ ĐƠN':<10} | {'TÊN ĐẠI LÝ':<20} | {'GIÁ TRỊ (VNĐ)':<15} | {'TRẠNG THÁI':<10}")
        print("-"*70)
        for order in orders:
            print(f"{order["id"]:<10} | {order["name"]:<20} | {order["price"]:<15,} | {order["status"]:<10}")


# CHỨC NĂNG 2: TẠO MỚI ĐƠN HÀNG ĐẠI LÝ
def add_order():
    print()
    print("--- TẠO MỚI ĐƠN HÀNG ---")
    while True:
        order_id = input("Nhập mã đơn hàng: ").strip().upper()
        if not order_id:
            print("Mã đơn hàng không được để trống!")
        else:
            break
    
    for order in orders:
        if order_id == order["id"]:
            print(f"[Lỗi]: Mã đơn hàng này đã tồn tại trong hệ thống!")
            return
    else:
        # Nhập tên đại lý
        while True:
            agent_name = input("Nhập tên đại lý: ").strip().title()
            if not agent_name:
                print("Tên đại lý không được để trống!")
            else:
                break
        
        # Nhập giá trị đơn hàng 
        while True:
            total_amount = input("Nhập giá trị đơn hàng: ").strip()
            if not total_amount:
                print("Giá trị đơn hàng không được để trống!")
                continue
            
            if not total_amount.isdigit():
                print("Giá trị đơn hàng không hợp lệ!")
                continue

            else:
                total_amount = int(total_amount)
                break
        
        new_order = {
            "id": order_id,
            "name": agent_name,
            "price": total_amount,
            "status": "Unpaid"
        }

        orders.append(new_order)
        print(f"[Thành công]: Đơn hàng {order_id} đã được tạo thành công!")

# CHỨC NĂNG 3: CẬP NHẬT TRẠNG THÁI THANH TOÁN
def update_order():
    print()
    print("--- CẬP NHẬT TRẠNG THÁI THANH TOÁN ---")
    while True:
        order_id = input("Nhập mã đơn hàng cần cập nhật: ").strip().upper()
        if not order_id:
            print("Mã đơn hàng không được để trống!")
        else:
            break

    for order in orders:
        if order_id == order["id"]:
            if order["status"] == "Unpaid":
                order["status"] = "Paid"
                print(f"Tìm thấy đơn hàng của: {order['name']} (giá trị: {order['price']})")
                print(f"[Thành công]: Đơn hàng {order_id} đã được cập nhật trạng thái ĐÃ THANH TOÁN!")
            else:
                print("[Lỗi]: Đơn hàng này đã được thanh toán trước đó!")

            break
    else:
        print(f"[Lỗi]: Không tìm thấy đơn hàng nào có mã [{order_id}]!")


# CHỨC NĂNG 4: TÍNH TỔNG DOANH THU VÀ CHIẾT KHẨU
# CHỨC NĂNG 4: TÍNH TỔNG DOANH THU VÀ CHIẾT KHẨU
def calculate_revenue_and_discount():
    print()
    print("--- BÁO CÁO TÀI CHÍNH DOANH NGHIỆP ---")
    
    total_money = 0
    for order in orders:
        if order["status"] == "Paid":
            total_money += order["price"]

    if total_money >= 100000000:
        discount_rate = 5
    else:
        discount_rate = 0  

    discount_money = total_money * (discount_rate / 100)

    # In kết quả định dạng tiền tệ đẹp mắt
    print(f"+ Tổng doanh thu thực tế (Đã thanh toán): {total_money:,} VNĐ")
    print(f"+ Tỷ lệ chiết khấu áp dụng: {discount_rate}%")
    print(f"+ Số tiền chiết khấu đại lý nhận lại: {discount_money:,.0f} VNĐ")

    return total_money, discount_rate, discount_money
            

def main():
    choice = ""
    while choice != "5":
        print()
        print("="*30)
        print(f"{'QUẢN LÝ ĐƠN HÀNG - AGENT ORDER':<30}")
        print("="*30)
        print("1. Xem danh sách đơn hàng hiện có")
        print("2. Tạo mới đơn hàng đại lý")
        print("3. Cập nhật trạng thái thanh toán")
        print("4. Tính tổng doanh thu & chiết khấu")
        print("5. Thoát chương trình")
        print("="*30)
        choice = input("Chọn chức năng (1-5): ").strip()

        match choice:
            case "1":
                show_orders()
            case "2":
                add_order()
            case "3":
                update_order()
            case "4":
                calculate_revenue_and_discount()
            case "5":
                print("Thoát chương trình")
            case _:
                print("Chức năng không hợp lệ! Vui lòng chọn lại")

main()
