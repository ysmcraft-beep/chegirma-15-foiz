try:
    narx = float(input("Mahsulot narxini kiriting: "))
    miqdor = int(input("Mahsulot miqdorini kiriting: "))
except ValueError:
    print("Xato: narx son, miqdor esa butun son bo‘lishi kerak.")
    raise SystemExit(1)

if narx < 0 or miqdor < 0:
    print("Xato: narx va miqdor manfiy bo‘lishi mumkin emas.")
    raise SystemExit(1)

jami = narx * miqdor
chegirma = jami * 0.15
tolov = jami - chegirma

print(f"Chegirma: {chegirma:.2f}")
print(f"To‘lanadigan summa: {tolov:.2f}")
