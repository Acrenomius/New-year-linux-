# Linux Garland ✨

🇺🇿 **O‘zbekcha** | 🇬🇧 **English**

---

## 🇺🇿 O‘zbekcha

PyQt5 da yozilgan, Ubuntu/Linux ish stoli uchun yengil, to‘liq shaffof va ishingizga xalaqit bermaydigan (click-through) Yangi yil chiroqlari (girlyanda).

### Xususiyatlari
- To‘liq shaffof fon, tabiiy chayqaluvchi sim va ichki cho‘g‘lanma ipli (filament) haqiqiy lampalar
- Tasodifiy (random) yonib-o‘chish animatsiyasi
- Sichqoncha bosishlarini o‘tkazib yuboradi (oynalar bilan ishlashga xalaqit bermaydi)
- Yuqori paneldagi (System Tray) ikonka orqali oson boshqarish
- Wayland/X11 da to‘g‘ri tepada turishini avtomatik sozlaydi (`QT_QPA_PLATFORM=xcb`)

### O‘rnatish va ishga tushirish
```bash
sudo apt update && sudo apt install -y python3-pyqt5
git clone https://github.com/Acrenomius/New-year-linux-.git
cd New-year-linux-
python3 girlyanda_pro.py
```

# Terminalni yopganda ham orqa fonda ishlab turishi uchun:
nohup python3 girlyanda_pro.py >/dev/null 2>&1 &

### Boshqaruv
Yuqori paneldagi **System Tray ikonkasini** bosib:
- **Yashirish / Ko‘rsatish**
- **To‘xtatish / Davom ettirish**
- **Chiqish**
amallarini bajarishingiz mumkin.

### Litsenziya
MIT litsenziyasi ostida tarqatiladi. Batafsil ma’lumot uchun `LICENSE` fayliga qarang.

---

## 🇬🇧 English

Lightweight, transparent, click-through desktop Christmas lights for Ubuntu/Linux built with PyQt5.

### Features
- Transparent background with realistic swinging bulbs and filaments
- True random twinkling animation
- Click-through (does not block mouse clicks or windows)
- System tray icon to pause, hide, or quit easily
- Auto-handles Wayland/X11 positioning (`QT_QPA_PLATFORM=xcb`)

### Installation & Usage
```bash
sudo apt update && sudo apt install -y python3-pyqt5
git clone https://github.com/Acrenomius/New-year-linux-.git
cd New-year-linux-
python3 girlyanda_pro.py
```

# Run in the background (keeps running after closing the terminal):
nohup python3 girlyanda_pro.py >/dev/null 2>&1 &


### Controls
Use the **system tray icon** in the top panel to:
- **Hide / Show** the garland
- **Pause / Resume** animation
- **Quit** the application

### License
Distributed under the MIT License. See `LICENSE` for more information.
