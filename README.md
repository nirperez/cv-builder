# בניית קורות חיים — סקיל לקלוד (cv-builder)

הסקיל של **ניר פרץ, יועץ קריירה**, לבניית קורות חיים מקצועיים באנגלית (ATS-friendly) ללקוחות.

הוא מקבל קורות חיים ישנים + מסמך "מדריך לפגישת קורות חיים" (הערות + תמלול הפגישה), ובונה קורות חיים בוורד לפי הטמפלט הקבוע: גרסת עמוד אחד, עם האזורים הדינמיים מסומנים בצהוב.

---

## התקנה — הדרך הקלה

פתחו את **Claude Code** (או את לשונית Code באפליקציית Claude למחשב) והדביקו לו את ההודעה הזו:

> תתקין לי את הסקיל מהקישור הזה, לפי ההוראות לקלוד שב-README: https://github.com/nirperez/cv-builder

זהו. הסקיל נשמר בתיקיית הסקילים הקבועה של המשתמש, ויהיה זמין בכל שיחה מעכשיו.

## התקנה ב-claude.ai (באתר או באפליקציה, בצ'אט רגיל)

1. הורידו את הקובץ [cv-builder-skill.zip](https://raw.githubusercontent.com/nirperez/cv-builder/main/cv-builder-skill.zip)
2. היכנסו ל-Settings ← Capabilities
3. ודאו ש-**Code execution and file creation** מופעל (בלי זה סקילים לא עובדים)
4. תחת Skills לחצו **Upload skill** ובחרו את הקובץ

הסקיל נשמר בחשבון ויהיה זמין בכל שיחה. ספירת העמודים וה-PDF עובדים גם שם, דרך LibreOffice. אם העמוד מלא עד השורה האחרונה, כדאי לפתוח פעם אחת בוורד ולוודא שהוא עדיין עמוד אחד.

**כבר התקנתם גרסה קודמת?** מוחקים את הסקיל הישן ב-Skills ומעלים את ה-zip החדש.

## שימוש

כתבו לקלוד למשל: **"תבנה קורות חיים ללקוח חדש"** וצרפו את קורות החיים הישנים ואת מסמך מדריך הפגישה (או קובץ דגשים + תמלול).

---

## 🤖 הוראות לקלוד (Claude Code) — התקנה קבועה

If the user asked you to install this skill, do exactly this:

1. **Install it at the user level** (permanent, available in every project and session), not inside the current project folder:
   - Windows: `%USERPROFILE%\.claude\skills\cv-builder\`
   - macOS / Linux: `~/.claude/skills/cv-builder/`
2. Get the files — either:
   - `git clone https://github.com/nirperez/cv-builder.git` into a temp folder and copy the inner `cv-builder/` folder to the path above, or
   - download `https://github.com/nirperez/cv-builder/archive/refs/heads/main.zip`, extract, and copy the inner `cv-builder/` folder.
   The result must be `~/.claude/skills/cv-builder/SKILL.md` (not nested one level deeper, e.g. not `.../cv-builder/cv-builder/SKILL.md`).
3. Check that the folder contains `SKILL.md`, `assets/CV_Template.docx`, `references/`, `scripts/`.
4. Check the dependencies and tell the user (in Hebrew) about anything missing:
   - **Python 3** must be on PATH (`python --version`). The scripts use only the standard library — no pip installs needed.
   - Page count + PDF export (`scripts/pages.py`) uses **Microsoft Word** if present (Windows), otherwise **LibreOffice**. If neither is installed, the CV still builds, but page count must be checked manually in Word.
5. Tell the user in Hebrew that the skill is installed permanently, and that it will be available after they **start a new Claude Code session** (skills load at session start). Suggest a first test: "תבנה קורות חיים ללקוח חדש".

Do not modify the skill files during installation.

---

## סקיל נוסף: בניית פרופיל לינקדאין (linkedin-profile-branding)

באנר, כותרת ו-About ללינקדאין מתוך קורות החיים של מועמד, בשלושה שלבים עם אישור בין שלב לשלב.

הורדה: [linkedin-profile-branding.zip](https://raw.githubusercontent.com/nirperez/cv-builder/main/linkedin-profile-branding.zip)
התקנה: Plugins ← Add ← Upload plugin ← בוחרים את הקובץ.
