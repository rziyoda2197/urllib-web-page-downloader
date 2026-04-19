import urllib.request

def yuklab_ol(url, fayl_nomi):
    try:
        urllib.request.urlretrieve(url, fayl_nomi)
        print(f"Fayl {fayl_nomi} muvaffaqiyatli yuklab olingan.")
    except Exception as e:
        print(f"Fayl yuklashda xatolik yuz berdi: {e}")

url = input("URLni kiriting: ")
fayl_nomi = input("Fayl nomini kiriting: ")
yuklab_ol(url, fayl_nomi)
