atm_vault_balance = 50000000
user_account_balance = 10000000

MENU = """
============= SMART ATM =============
1. Xem số dư
2. Nạp tiền
3. Rút tiền
4. Kết thúc giao dịch
=====================================
"""

def display_balances():
    """
    Hàm hiển thị số dư tài khoản của người dùng và số tiền mặt hiện tại trong cây ATM.
    Sử dụng biến toàn cục để đọc dữ liệu và in ra màn hình.
    """
    global user_account_balance, atm_vault_balance
    print("--- SỐ DƯ TÀI KHOẢN ---")
    print(f"Tài khoản của bạn: {user_account_balance:,} VND")
    print(f"(Debug) Tiền mặt trong ATM: {atm_vault_balance:,} VND")


def deposit_money(amount):
    """
    Hàm thực hiện nạp tiền vào tài khoản và cập nhật vào khay chứa tiền của ATM.
    Tham số:
        amount (int): Số tiền người dùng muốn nạp vào.
    Trả về:
        bool: True nếu giao dịch nạp tiền thành công.
    """
    global user_account_balance, atm_vault_balance
    user_account_balance += amount
    atm_vault_balance += amount
    return True


def check_withdrawal_rules(amount):
    """
    Hàm kiểm tra các quy định và điều kiện rút tiền của hệ thống ATM.
    Tham số:
        amount (int): Số tiền khách hàng yêu cầu rút.
    Trả về:
        str: Trạng thái kiểm tra ("OK", "INSUFFICIENT_FUNDS", hoặc "ATM_OUT_OF_CASH").
    """
    global user_account_balance, atm_vault_balance
    
    fee = 1100
    total_deduction = amount + fee
    
    if total_deduction > user_account_balance:
        return "INSUFFICIENT_FUNDS"
        
    if amount > atm_vault_balance:
        return "ATM_OUT_OF_CASH"
        
    return "OK"


def execute_withdrawal(total_deduction, amount_to_dispense):
    """
    Hàm thực thi trừ tiền trong tài khoản và đẩy tiền mặt ra khỏi máy ATM.
    Tham số:
        total_deduction (int): Tổng số tiền bị trừ (bao gồm cả phí).
        amount_to_dispense (int): Số tiền gốc khách hàng nhận được.
    """
    global user_account_balance, atm_vault_balance
    
    user_account_balance -= total_deduction
    atm_vault_balance -= amount_to_dispense
    
    print("Giao dịch đang xử lý...")
    print(f"Phí giao dịch: 1,100 VND")
    print(f"Bạn đã rút thành công {amount_to_dispense:,} VND.")
    print(f"Số dư tài khoản còn lại: {user_account_balance:,} VND.")


def main():
    while True:
        print(MENU)
        
        try:
            choice = int(input("Vui lòng chọn giao dịch (1-4): "))
        except ValueError:
            print("Lỗi: Vui lòng nhập một số nguyên từ 1 đến 4!")
            continue
            
        if choice == 1:
            display_balances()
            
        elif choice == 2:
            print("--- NẠP TIỀN ---")
            try:
                amount = int(input("Nhập số tiền muốn nạp: "))
                if amount <= 0:
                    print("Số tiền không hợp lệ.")
                else:
                    if deposit_money(amount):
                        print(f"Giao dịch thành công! Số dư tài khoản hiện tại: {user_account_balance:,} VND.")
            except ValueError:
                print("Lỗi: Số tiền nạp phải là một số nguyên!")
                
        elif choice == 3:
            print("--- RÚT TIỀN ---")
            try:
                amount = int(input("Nhập số tiền cần rút: "))
                
                if amount <= 0:
                    print("Số tiền không hợp lệ.")
                    continue
                    
                if amount % 50000 != 0:
                    print("Số tiền rút phải là bội số của 50,000 VND.")
                    continue
                
                status = check_withdrawal_rules(amount)
                
                if status == "INSUFFICIENT_FUNDS":
                    print("Giao dịch thất bại: Số dư tài khoản không đủ để thực hiện giao dịch.")
                elif status == "ATM_OUT_OF_CASH":
                    print("Giao dịch thất bại: Máy ATM không đủ tiền mặt để phục vụ.")
                elif status == "OK":
                    fee = 1100
                    total_deduction = amount + fee
                    execute_withdrawal(total_deduction, amount)
                    
            except ValueError:
                print("Lỗi: Số tiền rút phải là một số nguyên!")
                
        elif choice == 4:
            print("Cảm ơn quý khách đã sử dụng dịch vụ!")
            break
            
        else:
            print("Lỗi: Chức năng không hợp lệ. Vui lòng chọn lại từ 1 đến 4.")


if __name__ == "__main__":
    main()