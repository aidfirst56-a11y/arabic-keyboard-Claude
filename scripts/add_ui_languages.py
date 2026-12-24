from pathlib import Path
import os
root=Path(os.environ["PROJECT_DIR"])
def rep(path,old,new):
 p=root/path;s=p.read_text(encoding="utf-8")
 if old not in s: raise SystemExit("Missing anchor: "+old[:80])
 p.write_text(s.replace(old,new,1),encoding="utf-8")
rep(Path("app/src/main/java/com/example/arkeyboard/Prefs.kt"),'    const val VIBRATE = "vibrate"','    const val UILANGUAGE = "ui_language"\n    const val VIBRATE = "vibrate"')
ui=r'''package com.example.arkeyboard
import android.content.Context
object UiText {
 private val en=mapOf("الإعدادات" to "Settings","المظهر والثيمات" to "Appearance & themes","التخطيط والحجم" to "Layout & size","الكتابة والاقتراحات" to "Typing & suggestions","اللمس والإحساس" to "Touch & feedback","الخصوصية والبيانات" to "Privacy & data","حول التطبيق" to "About","لغة الواجهة" to "Interface language","لغة واجهة التطبيق" to "Application interface language","العربية أو الإنجليزية أو الفرنسية. هذا الخيار لا يغيّر لغات الكتابة." to "Arabic, English or French. This does not change keyboard input languages.","التفعيل" to "Activation","رجوع" to "Back","الإصدار" to "Version","جرّب الكتابة هنا" to "Try typing here","اكتب هنا..." to "Type here...","الاقتراحات" to "Suggestions","الحافظة" to "Clipboard","الإحساس" to "Feedback","بياناتك" to "Your data")
 private val fr=mapOf("الإعدادات" to "Paramètres","المظهر والثيمات" to "Apparence et thèmes","التخطيط والحجم" to "Disposition et taille","الكتابة والاقتراحات" to "Saisie et suggestions","اللمس والإحساس" to "Toucher et retour","الخصوصية والبيانات" to "Confidentialité et données","حول التطبيق" to "À propos","لغة الواجهة" to "Langue de l’interface","لغة واجهة التطبيق" to "Langue de l’application","العربية أو الإنجليزية أو الفرنسية. هذا الخيار لا يغيّر لغات الكتابة." to "Arabe, anglais ou français. Ce choix ne modifie pas les langues de saisie.","التفعيل" to "Activation","رجوع" to "Retour","الإصدار" to "Version","جرّب الكتابة هنا" to "Essayez d’écrire ici","اكتب هنا..." to "Écrivez ici...","الاقتراحات" to "Suggestions","الحافظة" to "Presse-papiers","الإحساس" to "Retour tactile","بياناتك" to "Vos données")
 fun get(c:Context,s:String):String=when(Prefs.sp(c).getString(Prefs.UILANGUAGE,"ar")){"en"->en[s]?:s;"fr"->fr[s]?:s;else->s}
}
'''
(root / "app/src/main/java/com/example/arkeyboard/UiText.kt").write_text(ui,encoding="utf-8")
p=root / "app/src/main/java/com/example/arkeyboard/SettingsActivity.kt";s=p.read_text(encoding="utf-8")
def once(old,new):
 global s
 if old not in s: raise SystemExit("Missing SettingsActivity anchor: "+old[:80])
 s=s.replace(old,new,1)
once('        const val PAGE_ABOUT = 6','        const val PAGE_ABOUT = 6\n        const val PAGE_LANGUAGE = 7')
once('            PAGE_ABOUT -> { top("حول التطبيق"); aboutPage() }','            PAGE_ABOUT -> { top("حول التطبيق"); aboutPage() }\n            PAGE_LANGUAGE -> { top("لغة الواجهة"); languagePage() }')
once('        entry("🔒", "الخصوصية والبيانات", "مسح ما تعلّمته اللوحة وسجل الحافظة، اقتراحات الإنترنت", PAGE_PRIVACY)','        entry("🔒", "الخصوصية والبيانات", "مسح ما تعلّمته اللوحة وسجل الحافظة، اقتراحات الإنترنت", PAGE_PRIVACY)\n        entry("🌐", "لغة الواجهة", "العربية أو الإنجليزية أو الفرنسية", PAGE_LANGUAGE)')
once('    private fun layoutPage() {','''    private fun languagePage() {
        section("لغة واجهة التطبيق")
        val selected = when (Prefs.sp(this).getString(Prefs.UILANGUAGE, "ar")) { "en" -> 1; "fr" -> 2; else -> 0 }
        radios(listOf("العربية", "English", "Français"), selected) { i ->
            Prefs.sp(this).edit().putString(Prefs.UILANGUAGE, listOf("ar", "en", "fr")[i]).apply()
            recreate()
        }
        note("العربية أو الإنجليزية أو الفرنسية. هذا الخيار لا يغيّر لغات الكتابة.")
    }

    private fun layoutPage() {''')
for old,new in [
('text = title; textSize = 17f;','text = UiText.get(this@SettingsActivity, title); textSize = 17f;'),
('text = subtitle; textSize = 12f;','text = UiText.get(this@SettingsActivity, subtitle); textSize = 12f;'),
('text = t; textSize = 25f;','text = UiText.get(this@SettingsActivity, t); textSize = 25f;'),
('text = t; textSize = 15f;','text = UiText.get(this@SettingsActivity, t); textSize = 15f;'),
('text = t; textSize = 14f;','text = UiText.get(this@SettingsActivity, t); textSize = 14f;'),
('text = "‹  رجوع";','text = "‹  " + UiText.get(this@SettingsActivity, "رجوع");'),
('text = o; id = View.generateViewId();','text = UiText.get(this@SettingsActivity, o); id = View.generateViewId();'),
('hint = "اكتب هنا..."','hint = UiText.get(this@SettingsActivity, "اكتب هنا...")')]:
 once(old,new)
p.write_text(s,encoding="utf-8")
print("Added language selector and initial translations.")
