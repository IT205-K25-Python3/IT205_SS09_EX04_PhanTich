'''
Khoi tao order_list

Vong lap chinh:
    Hien thi menu chinh
    Nhap choice

    if  1 (Hien thi theo trang thai):
        Tao 4 danh sach trung gian cho 4 trang thai
        Duyet order_list, tach chuoi, gan vao danh sach tuong ung
        In tung danh sach ra man hinh

    if  2 (Them don hang moi):
        Nhap ma don hang
        Nhap trang thai (if trong thi mac dinh PENDING)
        Chuan hoa du lieu (loi, upper)
        Kiem tra trang thai co hop le khong
        Them vao order_list

    if  3 (Cap nhat trang thai):
        Nhap ma don hang can cap nhat
        Nhap trang thai moi
        Kiem tra ton tai trong danh sach
        Cap nhat chuoi moi (thay the phan sau dau " - ")

    if  4 (Thong ke):
        Duyet order_list, dem so luong cho tung trang thai
        In ket qua thong ke

    if  5 (Thoat):
        Ket thuc chuong trinh

'''
order_list = [
    "GE001 - PENDING",
    "GE002 - PENDING",
    "GE003 - DELIVERING",
    "GE004 - CANCELLED"
]

VALID_STATUSES = ["PENDING", "DELIVERING", "COMPLETED", "CANCELLED"]

def show_main_menu():
    print("\n===== HE THONG DIEU PHOI DON HANG GRAB EXPRESS =====")
    print("1. Hien thi don hang theo trang thai")
    print("2. Them don hang moi")
    print("3. Cap nhat trang thai don hang")
    print("4. Thong ke so luong don hang")
    print("5. Thoat chuong trinh")
    print("=" * 50)

def display_by_status():
    print("\n--- DANH SACH DON HANG THEO TRANG THAI ---")
    
    pending_list = []
    delivering_list = []
    completed_list = []
    cancelled_list = []

    for order in order_list:
        parts = order.split(" - ")
        if len(parts) == 2:
            status = parts
            if status == "PENDING":
                pending_list.append(order)
            elif status == "DELIVERING":
                delivering_list.append(order)
            elif status == "COMPLETED":
                completed_list.append(order)
            elif status == "CANCELLED":
                cancelled_list.append(order)

    print(f"\nPENDING ({len(pending_list)}):")
    for item in pending_list: print(f"  - {item}")
    
    print(f"\nDELIVERING ({len(delivering_list)}):")
    for item in delivering_list: print(f"  - {item}")
    
    print(f"\nCOMPLETED ({len(completed_list)}):")
    for item in completed_list: print(f"  - {item}")
    
    print(f"\nCANCELLED ({len(cancelled_list)}):")
    for item in cancelled_list: print(f"  - {item}")

def add_new_order():
    print("\n--- THEM DON HANG MOI ---")
    raw_code = input("Nhap ma don hang: ")
    raw_status = input("Nhap trang thai (PENDING, DELIVERING, COMPLETED, CANCELLED) [Mac dinh: PENDING]: ")

    order_code = raw_code.strip().upper()
    order_status = raw_status.strip().upper()

    if not order_code:
        print("  -> Loi: Ma don hang khong duoc de trong!")
        return

    if not order_status:
        order_status = "PENDING"

    if order_status not in VALID_STATUSES:
        print(f"  -> Loi: Trang thai '{order_status}' khong hop le! Chi cho phep: {', '.join(VALID_STATUSES)}")
        return

    new_order = f"{order_code} - {order_status}"
    order_list.append(new_order)
    print(f"  -> Da them thanh cong: {new_order}")

def update_order_status():
    print("\n--- CAP NHAT TRANG THAI DON HANG ---")
    target_code = input("Nhap ma don hang can cap nhat: ").strip().upper()
    
    if not target_code:
        print("  -> Loi: Ma don hang khong duoc de trong!")
        return

    found_index = -1
    for i, order in enumerate(order_list):
        if order.startswith(f"{target_code} -"):
            found_index = i
            break

    if found_index == -1:
        print(f"  -> Loi: Khong tim thay don hang voi ma '{target_code}'!")
        return

    new_status = input("Nhap trang thai moi: ").strip().upper()
    if new_status not in VALID_STATUSES:
        print(f"  -> Loi: Trang thai '{new_status}' khong hop le!")
        return

    old_order = order_list[found_index]
    parts = old_order.split(" - ")
    new_order = f"{parts} - {new_status}"
    
    order_list[found_index] = new_order
    print(f"  -> Da cap nhat thanh cong: {old_order} => {new_order}")

def show_statistics():
    print("\n----- THONG KE DON HANG THEO TRANG THAI -----")
    
    stats = {
        "PENDING": 0,
        "DELIVERING": 0,
        "COMPLETED": 0,
        "CANCELLED": 0
    }

    for order in order_list:
        parts = order.split(" - ")
        if len(parts) == 2:
            status = parts
            if status in stats:
                stats[status] += 1

    total_orders = len(order_list)
    
    print(f"PENDING: {stats['PENDING']}")
    print(f"DELIVERING: {stats['DELIVERING']}")
    print(f"COMPLETED: {stats['COMPLETED']}")
    print(f"CANCELLED: {stats['CANCELLED']}")
    print(f"------------------------------------")
    print(f"Tong so don hang: {total_orders}")

def main():
    while True:
        show_main_menu()
        choice = input(" chuc nang (1-5): ")

        if choice == '1':
            display_by_status()
        elif choice == '2':
            add_new_order()
        elif choice == '3':
            update_order_status()
        elif choice == '4':
            show_statistics()
        elif choice == '5':
            print("\nThoat chuong trinh. Cam on da su dung!")
            break
        else:
            print("choice khong hop le, vui long nhap lai!")

if __name__ == "__main__":
    main()