import tkinter as tk
from tkinter import messagebox

def plaka_dogrula(plaka_girisi):
    """
    TR Plaka formatını (01-81 rakam + 1-3 harf + 1-4 rakam) 
    DFA mantığıyla doğrulayan fonksiyon.
    """
   
    plaka = plaka_girisi.replace(" ", "").upper()
    
    # 1. ADIM: Şehir Kodu Kontrolü (01-81)
    if len(plaka) < 3 or not plaka[:2].isdigit():
        return False
    
    sehir_kodu = int(plaka[:2])
    if not (1 <= sehir_kodu <= 81):
        return False
    
    #  2. ADIM: DFA Simülasyonu (Harf ve Rakam Grupları)
   
    state = 2 
    
   
    for char in plaka[2:]:
        if state == 2: 
            # Durum 2: Mutlaka en az 1 harf gelmeli 
            state = 3 if char.isalpha() else "TRAP"
            
        elif state == 3:
            # Durum 3: 2. harf gelebilir veya son rakam grubu başlayabilir
            if char.isalpha(): state = 4
            elif char.isdigit(): state = 6
            else: state = "TRAP"
            
        elif state == 4:
            # Durum 4: 3. harf gelebilir veya son rakam grubu başlayabilir
            if char.isalpha(): state = 5
            elif char.isdigit(): state = 6
            else: state = "TRAP"
            
        elif state == 5:
            # Durum 5: 3 harf hakkı doldu, artık sadece rakam gelmeli
            state = 6 if char.isdigit() else "TRAP"
            
        elif state in [6, 7, 8]:
            # Durum 6,7,8: Son rakam grubu (en fazla 4 rakam) 
            state = state + 1 if char.isdigit() else "TRAP"
            
        elif state == 9:
            # Durum 9: 4 rakam doldu, daha fazla karakter gelemez
            state = "TRAP"
            
        # Eğer geçersiz bir karaktere rastlanırsa otomat hata durumuna düşer
        if state == "TRAP":
            return False

    # Kabul Durumları: En az bir rakamla biten 6, 7, 8 veya 9 nolu durumlar
    return state in [6, 7, 8, 9]

# 3. ADIM: Kullanıcı Arayüzü 
def sonuc_goster():
    kullanici_girdisi = entry.get()
    if plaka_dogrula(kullanici_girdisi):
        messagebox.showinfo("Sonuç", f"'{kullanici_girdisi}'\nGirdiğiniz plaka geçerli ✅")
    else:
        messagebox.showerror("Sonuç", f"'{kullanici_girdisi}'\nGirdiğiniz plaka geçersiz ❌")

# Pencere Tasarımı
root = tk.Tk()
root.title(" Biçimsel Diller ve Otomatlar Proje")
root.geometry("450x250")

tk.Label(root, text="TR Plaka Doğrulama Sistemi", font=("Arial", 18, "bold")).pack(pady=10)
tk.Label(root, text="il plaka kodunu 2 basamaklı olucak şekilde giriniz.").pack()

entry = tk.Entry(root, font=("Arial", 20), justify='center')
entry.pack(pady=10)

btn = tk.Button(root, text="DFA İle Kontrol Et", command=sonuc_goster, bg="#AF4C7D", fg="white")
btn.pack(pady=10)

root.mainloop()