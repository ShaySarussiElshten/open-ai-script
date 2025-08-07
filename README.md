# OpenAI Chat Script 🤖

סקריפט Python פשוט וידידותי לשיחה עם מודלי GPT של OpenAI.

## מה הסקריפט כולל?

- שיחה אינטראקטיבית עם AI
- שאלות יחידות מהקוד
- תמיכה בעברית ואנגלית
- שימוש ב-`gpt-4o-mini` - המודל הזול ביותר בסדרת GPT-4

## התקנה 📦

1. התקן את החבילות הנדרשות:
```bash
pip install -r requirements.txt
```

2. הגדר את מפתח ה-API:

### אפשרות 1: קובץ .env (מומלץ)
צור קובץ `.env` בתיקיית הפרויקט:
```
OPENAI_API_KEY=your_openai_api_key_here
```

### אפשרות 2: משתנה סביבה
```bash
export OPENAI_API_KEY="המפתח_שלך"
```

### אפשרות 3: ישירות בקוד
ערוך את `openai_chat.py` ושנה את הקו:
```python
api_key = "המפתח_שלך"
```

## שימוש 🚀

### הפעלה בסיסית
```bash
python openai_chat.py
```

זה יפעיל:
1. דוגמה לשאלה יחידה
2. מצב צ'אט אינטראקטיבי

### שימוש מהקוד
```python
from openai_chat import OpenAIChat

# צור מחלקת צ'אט
chat = OpenAIChat(api_key="המפתח_שלך")

# שאל שאלה
answer = chat.ask_question("מה המשמעות של החיים?")
print(answer)
```

## תכונות 🌟

### מצב אינטראקטיבי
- כתוב שאלות והקבל תשובות מיידיות
- כתוב `exit` או `יציאה` לסיום
- תמיכה ב-Ctrl+C לעצירה מהירה

### אפשרויות התאמה
```python
chat = OpenAIChat(
    api_key="המפתח_שלך",
    model="gpt-4o-mini"  # או כל מודל אחר
)

answer = chat.ask_question(
    question="השאלה שלך",
    system_message="הגדרת הקשר למודל",  # אופציונלי
    max_tokens=1500  # מקסימום מילים בתשובה
)
```

## מודלים נתמכים 🎯

- `gpt-4o-mini` - הזול ביותר וחכם (ברירת מחדל)
- `gpt-4o` - המהיר והחכם ביותר
- `gpt-4-turbo` - איזון טוב בין מהירות ועלות
- `gpt-3.5-turbo` - הזול ביותר בכלל

## דוגמאות לשימוש 💡

```python
# שאלה עם הקשר מערכת
answer = chat.ask_question(
    "איך אני פותר את הבעיה הזאת?",
    system_message="אתה מתכנת Python מנוסה ומסביר בעברית"
)

# שאלה קצרה
answer = chat.ask_question("מה זה Python?")
```

## פתרון בעיות 🔧

### שגיאות נפוצות:
1. **"API key is required"** - וודא שהגדרת את המפתח נכון
2. **"Rate limit exceeded"** - חכה מספר דקות ונסה שוב
3. **"Invalid API key"** - בדוק שהמפתח נכון ופעיל

### טיפים לחיסכון:
- השתמש ב-`gpt-4o-mini` לשאלות פשוטות
- הגבל את `max_tokens` לקבלת תשובות קצרות יותר
- השתמש ב-`system_message` להנחיה מדויקת

## רישיון 📄

קוד חופשי לשימוש אישי וחינוכי.

---

נוצר עם ❤️ לקהילת המפתחים הישראלית 