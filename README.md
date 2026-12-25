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
git clone [https://github.com/acrenomius/linux-garland.git](https://github.com/acrenomius/linux-garland.git)
cd linux-garland
python3 girlyanda_pro.py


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
git clone [https://github.com/acrenomius/linux-garland.git](https://github.com/acrenomius/linux-garland.git)
cd linux-garland
python3 girlyanda_pro.py