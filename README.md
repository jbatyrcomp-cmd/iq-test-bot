# 🧠 IQ Test Telegram Bot (Bazasiz • Vercel Ready)

O'zbek, Rus va Ingliz tillarida ishlovchi, **hech qanday ma'lumotlar bazasisiz (100% stateless)** to'g'ridan-to'g'ri **Vercel**'da ishlaydigan IQ test Telegram boti.

## Imkoniyatlar
- ⚡ **Bazasiz va bepul (Vercel Serverless):** PostgreSQL, SQLite yoki Redis talab qilmaydi — test holati Telegram `callback_data` ichida xavfsiz uzatiladi.
- 🌐 **3 ta til:** O'zbek, Rus, Ingliz (`/start` orqali tanlanadi)
- 🧠 **500 ta takrorlanmas savollar bazasi:** har bir testda 500 ta savoldan tasodifiy 15 ta noyob savol tanlanadi
- ⚖️ **Aqlli IQ hisoblash:** savol qiyinlik darajasi (1–3) va sarflangan vaqt asosida 70–145 shkalada baholash
- 📄 **PDF Sertifikat:** test yakunida foydalanuvchi ismi, IQ bali, darajasi va sertifikat ID si tushirilgan A4 PDF sertifikat yuboriladi

---

## Vercel'da ishga tushirish (3 qadam)

1. Loyihani **GitHub**'ga yuklang va **Vercel**'da import qiling (`Deploy`).
2. Vercel **Settings → Environment Variables** bo'limiga quyidagilarni kiriting:
   - `BOT_TOKEN` — `@BotFather` dan olingan token
   - `WEBHOOK_SECRET` — ixtiyoriy maxfiy so'z (masalan: `iq_secret_2026`)
   - `QUESTIONS_PER_TEST` — `15` (ixtiyoriy)
3. Deploy tugagach, brauzerda quyidagi havolani **1 marta** oching:
   ```
   https://sizning-loyihangiz.vercel.app/api/webhook?setup=1
   ```
   Ekranda `{"ok": true, ...}` chiqsa — bot tayyor!
