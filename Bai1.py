amount_money = int(input("Nhap so tien hoa don ban dau : "))
if amount_money > 500000:
    discount_amount = amount_money * 0.1
    print(f"So tien duoc giam gia: {discount_amount} VND")
else:
    discount_amount = 0

final_amount = amount_money - discount_amount
print(f"So tien khach phai tra: {final_amount} VND")