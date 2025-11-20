Students = {}
savol_str = input("""
1. Student qo'shish
2. Barcha studentlarni chiqarish
3. Studentni ko'rish (ID bo'yicha)
4. Studentni o'chirish
Buyruqlardan birini tanlang (raqam kiriting): """)

#
try:
    savol = int(savol_str)
except ValueError:
    print("Xatolik: Faqat son kiritishingiz kerak edi.")
    exit()

# 1-vazifa: 
if savol == 1
    student_id = int(input("Student ID kiriting: "))
    ism = input("Ismi: ")
    familiya = input("Familiyasi: ")
    guruh_nomi = input("Guruh nomi: ")
    Students[student_id] = (ism, familiya, guruh_nomi)
    print(f"Student muvaffaqiyatli qo'shildi. Hozir {Students}")

# 2-vazifa:
elif savol == 2
    if not Students:
        print("Lug'atda studentlar mavjud emas")
    else:
        print("\n Ro'yxat ")
        for student_id, ma_lumotlar in Students.items():
            ism, familiya, guruh = ma_lumotlar
            print(f"ID: {student_id}, Ism: {ism}, Familiya: {familiya}, Guruh: {guruh}")

# 3-vazifa
elif savol == 3
    student_id = int(input("Qidirilayotgan studeny ni ID sini kiritgin "))
    if student_id in Students:
        ism, familiya, guruh = Students[student_id]
        print(f"ID {student_id} ga tegishli ma'lumotlar: Ism: {ism}, Familiya: {familiya}, Guruh: {guruh}")
    else:
        print(f"Xatolik: ID {student_id} topilmadi")

# 4-vazifa
elif savol == 4
    student_id = int(input("O'chiriladigan student ID ni kirit "))
    if student_id in Students:
        del Students[student_id]
        print(f"ID {student_id} Hozirgi lug'at: {Students}")
    else:
        print(f"Xatolik: ID {student_id} yoq ")
else:
    print(" 1 dan 4 gacha son kiriting")
