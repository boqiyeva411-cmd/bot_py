# Nilufar — 6 sahifali romantik web-sovg‘a

Python 3.11 + Flask asosida ishlaydi. 6 bosqichli dramatik romantik hikoya, sahnalar orasida fade transition, gulbarglar canvas animatsiyasi, progress bar, mobil mos dizayn va yakuniy kulminatsiya mavjud.

## Ishga tushirish

```bash
python3.11 -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
python app.py
```
Brauzer: http://127.0.0.1:5000

## Tahrirlash
- Hikoya matnlari: `app.py` ichidagi `STORY`
- Sahifa tuzilishi: `templates/index.html`
- Dizayn va animatsiya: `static/css/style.css`
- Interaktiv sahifalar va gulbarglar: `static/js/main.js`

Internetga chiqarishda Flask debug rejimini o‘chiring va production server ishlating.
