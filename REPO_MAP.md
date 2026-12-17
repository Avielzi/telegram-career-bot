# מפת הריפו (REPO_MAP)

> קובץ שנוצר אוטומטית. לא עורכים ידנית. מריצים מחדש:
> `python3 .claude/repo-map/repo_map.py`
> הגרסה ל-Claude: [`repo-map.json`](./repo-map.json). הגלובוס האינטראקטיבי: [`repo-map.html`](./repo-map.html) (מורידים ופותחים בדפדפן).

**7 קבצים, 1 קשרים, 0 הפניות שבורות.**

## תרשים

חץ מלא: קישור Markdown. חץ מקווקו: אזכור נתיב בתוך `backticks`. חץ עבה: import בקוד. צבע לפי `status`: ירוק approved, צהוב experimental, כתום draft, אפור deprecated, לבן בלי סטטוס. החצים שיוצאים מ-`INDEX.md` ומ-`README.md` לא מצוירים כי הם מפנים כמעט לכל קובץ. הם מופיעים בטבלאות וב-JSON.

```mermaid
flowchart LR
  n__gitattributes[".gitattributes"]
  n_README_md["README.md"]
  n_gitignore["gitignore"]
  n_main_py["main.py"]
  n_render_yaml["render.yaml"]
  n_requirements_txt["requirements.txt"]
  subgraph n_dir__claude[".claude/"]
    n__claude_settings_json["settings.json"]
  end
```

## הקבצים המרכזיים

הקבצים שהכי הרבה קבצים אחרים מפנים אליהם.

| קובץ | נכנסים | יוצאים | סטטוס |
|---|---|---|---|
| [`requirements.txt`](./requirements.txt) | 1 | 0 | - |

## כל הקבצים

| קובץ | סוג | סטטוס | נכנסים | יוצאים | כותרת |
|---|---|---|---|---|---|
| [`.claude/settings.json`](./.claude/settings.json) | config | - | 0 | 0 |  |
| [`.gitattributes`](./.gitattributes) | asset | - | 0 | 0 |  |
| [`README.md`](./README.md) | doc | - | 0 | 1 | 🚀 IT Career Analysis Telegram Bot |
| [`gitignore`](./gitignore) | asset | - | 0 | 0 |  |
| [`main.py`](./main.py) | code | - | 0 | 0 |  |
| [`render.yaml`](./render.yaml) | config | - | 0 | 0 |  |
| [`requirements.txt`](./requirements.txt) | asset | - | 1 | 0 |  |

## בריאות הריפו

### הפניות שבורות

אין.

### קבצים ששום קובץ לא מפנה אליהם

- `README.md`
- `main.py`
