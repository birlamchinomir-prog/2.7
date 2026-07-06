kitoblar = {}


def menu_korsat():
    print()
    print("=== KUTUBXONA ===")
    print("1. Kitob qo'shish")
    print("2. Barcha kitoblarni ko'rish")
    print("3. Kitobni ijaraga berish")
    print("4. Kitobni qaytarish")
    print("5. Kitob qidirish")
    print("6. Mavjud kitoblarni ko'rish")
    print("7. Ijaradagi kitoblarni ko'rish")
    print("8. Muallif bo'yicha qidirish")
    print("9. Kitobni o'chirish")
    print("10. Chiqish")
    print()


def kitob_qoshish():
    nomi = input("Kitob nomini kiriting: ")
    if nomi in kitoblar:
        print(f"{nomi} allaqachon ro'yxatda mavjud")
        return
    muallif = input("Muallifni kiriting: ")
    nusxa_soni = int(input("Nusxalar sonini kiriting: "))
    kitoblar[nomi] = {
        "muallif": muallif,
        "jami_nusxa": nusxa_soni,
        "mavjud_nusxa": nusxa_soni
    }
    print(f"{nomi} kutubxonaga qo'shildi")


def barcha_kitoblar():
    if len(kitoblar) == 0:
        print("Kutubxona bo'sh")
        return
    print("=== Barcha kitoblar ===")
    for nomi in kitoblar:
        malumot = kitoblar[nomi]
        print(f"{nomi} - {malumot['muallif']}: {malumot['mavjud_nusxa']}/{malumot['jami_nusxa']} nusxa mavjud")


def kitob_ijaraga_berish():
    nomi = input("Ijaraga beriladigan kitob nomini kiriting: ")
    if nomi not in kitoblar:
        print(f"{nomi} kutubxonada topilmadi")
        return
    if kitoblar[nomi]["mavjud_nusxa"] <= 0:
        print(f"{nomi} kitobining barcha nusxalari ijarada")
        return
    kitoblar[nomi]["mavjud_nusxa"] -= 1
    print(f"{nomi} ijaraga berildi")
    print(f"Qolgan mavjud nusxa: {kitoblar[nomi]['mavjud_nusxa']}")


def kitob_qaytarish():
    nomi = input("Qaytarilayotgan kitob nomini kiriting: ")
    if nomi not in kitoblar:
        print(f"{nomi} kutubxonada topilmadi")
        return
    if kitoblar[nomi]["mavjud_nusxa"] >= kitoblar[nomi]["jami_nusxa"]:
        print("Barcha nusxalar allaqachon kutubxonada")
        return
    kitoblar[nomi]["mavjud_nusxa"] += 1
    print(f"{nomi} qaytarildi")
    print(f"Mavjud nusxa: {kitoblar[nomi]['mavjud_nusxa']}")


def kitob_qidirish():
    nomi = input("Qidirilayotgan kitob nomini kiriting: ")
    if nomi in kitoblar:
        malumot = kitoblar[nomi]
        print(f"Nomi: {nomi}")
        print(f"Muallif: {malumot['muallif']}")
        print(f"Mavjud: {malumot['mavjud_nusxa']}/{malumot['jami_nusxa']}")
    else:
        print(f"{nomi} kutubxonada topilmadi")


def mavjud_kitoblar():
    topildi = False
    print("=== Mavjud kitoblar ===")
    for nomi in kitoblar:
        if kitoblar[nomi]["mavjud_nusxa"] > 0:
            print(f"{nomi}: {kitoblar[nomi]['mavjud_nusxa']} nusxa")
            topildi = True
    if not topildi:
        print("Hozircha mavjud kitob yo'q")


def ijaradagi_kitoblar():
    topildi = False
    print("=== Ijaradagi kitoblar ===")
    for nomi in kitoblar:
        ijarada = kitoblar[nomi]["jami_nusxa"] - kitoblar[nomi]["mavjud_nusxa"]
        if ijarada > 0:
            print(f"{nomi}: {ijarada} nusxa ijarada")
            topildi = True
    if not topildi:
        print("Hozircha ijaradagi kitob yo'q")


def muallif_boyicha_qidirish():
    muallif = input("Muallif ismini kiriting: ")
    topildi = False
    print(f"=== {muallif} kitoblari ===")
    for nomi in kitoblar:
        if kitoblar[nomi]["muallif"].lower() == muallif.lower():
            print(f"- {nomi}")
            topildi = True
    if not topildi:
        print(f"{muallif} muallifining kitobi topilmadi")


def kitob_ochirish():
    nomi = input("O'chirmoqchi bo'lgan kitob nomini kiriting: ")
    if nomi in kitoblar:
        del kitoblar[nomi]
        print(f"{nomi} kutubxonadan o'chirildi")
    else:
        print(f"{nomi} kutubxonada topilmadi")


def dastlabki_malumot_yuklash():
    kitoblar["O'tkan kunlar"] = {"muallif": "Abdulla Qodiriy", "jami_nusxa": 5, "mavjud_nusxa": 5}
    kitoblar["Mehrobdan chayon"] = {"muallif": "Abdulla Qodiriy", "jami_nusxa": 3, "mavjud_nusxa": 3}
    kitoblar["Sariq devni minib"] = {"muallif": "Xudoyberdi To'xtaboyev", "jami_nusxa": 4, "mavjud_nusxa": 4}


def dastur_haqida():
    print()
    print("Bu dastur kutubxona kitoblarini boshqarish uchun yaratilgan.")
    print("Kitob qo'shish, ijaraga berish va qaytarishni kuzatish mumkin.")
    print()


def asosiy_dastur():
    dastlabki_malumot_yuklash()
    dastur_haqida()

    while True:
        menu_korsat()
        tanlov = input("Amalni tanlang (1-10): ")

        if tanlov == "1":
            kitob_qoshish()
        elif tanlov == "2":
            barcha_kitoblar()
        elif tanlov == "3":
            kitob_ijaraga_berish()
        elif tanlov == "4":
            kitob_qaytarish()
        elif tanlov == "5":
            kitob_qidirish()
        elif tanlov == "6":
            mavjud_kitoblar()
        elif tanlov == "7":
            ijaradagi_kitoblar()
        elif tanlov == "8":
            muallif_boyicha_qidirish()
        elif tanlov == "9":
            kitob_ochirish()
        elif tanlov == "10":
            print("Dastur yakunlandi. Xayr!")
            break
        else:
            print("Noto'g'ri tanlov, 1 dan 10 gacha son kiriting")


asosiy_dastur()