# Image Formatter Bot — Phase 1

Ei phase e bot ta shudhu ekta chobi receive korte pare ar download kore
confirm kore je pipeline thik kaj korche. Real OCR/AI analysis Phase 2-3 e ashbe.

## Setup

### 1. BotFather theke token নাও
1. Telegram e `@BotFather` er sathe chat খোলো
2. `/newbot` pathao, নাম আর username দাও
3. যে token টা দেবে, সেটা কপি করে রাখো

### 2. Gemini API key নাও (free)
1. https://aistudio.google.com/apikey এ যাও
2. Google account দিয়ে login করো
3. "Create API key" এ ক্লিক করে key টা কপি করো
   (free tier যথেষ্ট generous — এই বটের জন্য যথেষ্ট হবে)

### 3. Project setup
```bash
# Python 3.10+ lagbe
python3 -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate

pip install -r requirements.txt
```

### 4. .env file বানাও
```bash
cp .env.example .env
```
তারপর `.env` file খুলে `BOT_TOKEN` আর `GEMINI_API_KEY` বসাও।

### 5. Bot চালাও
```bash
python main.py
```

Telegram এ নিজের bot এর সাথে chat খুলে `/start` পাঠাও — welcome message আসবে।
তারপর যেকোনো ছবি পাঠাও — bot সেটা download করে "processing" message ফেরত দেবে।
এই মুহূর্তে এটাই expected — কারণ real analysis logic Phase 2 এ আসবে।

## Project Structure
```
image-formatter-bot/
├── main.py              # Bot এর entry point
├── requirements.txt
├── .env.example
├── config/
│   └── settings.py       # সব environment variable এখান থেকে load হয়
├── handlers/
│   ├── start.py          # /start, /help
│   ├── format_cmd.py      # /format text | image
│   └── photo.py           # ছবি receive/download (Phase 1 placeholder)
├── utils/                 # Phase 2+ এ OCR/AI helper functions এখানে যাবে
├── assets/fonts/           # Phase 4 এ image-table বানানোর জন্য Bangla font এখানে রাখা হবে
├── temp/                   # Downloaded ছবি সাময়িকভাবে থাকে
└── logs/                   # bot.log এখানে তৈরি হয়
```

## Next: Phase 2
Phase 2 তে যোগ হবে:
- Gemini vision API দিয়ে ছবি সরাসরি পাঠিয়ে OCR + প্রাথমিক তথ্য বের করা
- ফলাফল JSON আকারে structure করা (title, date fields, table rows, notes)
