from pathlib import Path
import os
import re

root = Path(os.environ["PROJECT_DIR"])
path = root / "app/src/main/java/com/example/arkeyboard/SettingsActivity.kt"
source = path.read_text(encoding="utf-8")

def replace_fun(name, new_block):
    global source
    pattern = rf'    private fun {name}\(.*?(?=\n    private fun |\n    /\*\*|\n}})'
    match = re.search(pattern, source, re.S)
    if not match:
        raise SystemExit(f"Could not locate SettingsActivity.{name}()")
    source = source[:match.start()] + new_block + source[match.end():]

old_surface = '''        val sv = ScrollView(this)
        sv.layoutDirection = View.LAYOUT_DIRECTION_RTL'''
new_surface = '''        val sv = ScrollView(this)
        sv.setBackgroundColor(Color.parseColor("#F3F5FA"))
        sv.layoutDirection = View.LAYOUT_DIRECTION_RTL'''
if old_surface not in source:
    raise SystemExit("ScrollView styling anchor missing")
source = source.replace(old_surface, new_surface, 1)

old_padding = '            setPadding(dp(18), dp(24), dp(18), dp(48))'
new_padding = '            setPadding(dp(16), dp(18), dp(16), dp(40))'
if old_padding not in source:
    raise SystemExit("Settings page padding anchor missing")
source = source.replace(old_padding, new_padding, 1)

replace_fun("header", '''    private fun header(t: String) {
        val card = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            layoutDirection = View.LAYOUT_DIRECTION_RTL
            setPadding(dp(18), dp(18), dp(18), dp(18))
            background = GradientDrawable(GradientDrawable.Orientation.TL_BR,
                intArrayOf(Color.parseColor("#243B80"), Color.parseColor("#4668C8"))).apply {
                cornerRadius = dp(20).toFloat()
            }
            elevation = dp(3).toFloat()
        }
        card.addView(TextView(this).apply {
            text = t; textSize = 25f; setTypeface(typeface, Typeface.BOLD)
            setTextColor(Color.WHITE)
        })
        card.addView(TextView(this).apply {
            text = "ArKeyboard  •  كتابة أسهل، وتحكم أكبر"
            textSize = 12f; setTextColor(Color.parseColor("#E1E8FF"))
            setPadding(0, dp(5), 0, 0)
        })
        box.addView(card, LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT).apply {
            bottomMargin = dp(10)
        })
    }''')

replace_fun("section", '''    private fun section(t: String) {
        box.addView(TextView(this).apply {
            text = t; textSize = 15f; setTypeface(typeface, Typeface.BOLD)
            setTextColor(Color.parseColor("#3456A8"))
            setPadding(dp(2), dp(18), 0, dp(7))
        })
    }''')

replace_fun("label", '''    private fun label(t: String) {
        box.addView(TextView(this).apply {
            text = t; textSize = 14f; setTextColor(Color.parseColor("#30384A"))
            setPadding(dp(4), dp(8), dp(4), dp(2))
        })
    }''')

replace_fun("note", '''    private fun note(t: String) {
        val view = TextView(this).apply {
            text = t; textSize = 12f; setTextColor(Color.parseColor("#596579"))
            setPadding(dp(12), dp(9), dp(12), dp(9))
            background = GradientDrawable().apply {
                setColor(Color.parseColor("#E9EEF8")); cornerRadius = dp(11).toFloat()
            }
        }
        box.addView(view, LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT).apply {
            setMargins(0, dp(3), 0, dp(5))
        })
    }''')

replace_fun("button", '''    private fun button(t: String, onClick: () -> Unit) {
        val action = Button(this).apply {
            text = t; isAllCaps = false; textSize = 14f
            setTextColor(Color.WHITE)
            background = GradientDrawable().apply {
                setColor(Color.parseColor("#3D5FC0")); cornerRadius = dp(13).toFloat()
            }
            setPadding(dp(14), dp(9), dp(14), dp(9))
            elevation = dp(2).toFloat()
            setOnClickListener { onClick() }
        }
        box.addView(action, LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT).apply {
            setMargins(0, dp(4), 0, dp(5))
        })
    }''')

replace_fun("sw", '''    private fun sw(t: String, key: String, def: Boolean) {
        val row = LinearLayout(this).apply {
            orientation = LinearLayout.HORIZONTAL
            gravity = Gravity.CENTER_VERTICAL
            layoutDirection = View.LAYOUT_DIRECTION_RTL
            setPadding(dp(13), dp(8), dp(10), dp(8))
            background = GradientDrawable().apply {
                setColor(Color.WHITE); cornerRadius = dp(14).toFloat()
                setStroke(dp(1), Color.parseColor("#E4E9F2"))
            }
            elevation = dp(1).toFloat()
        }
        row.addView(TextView(this).apply {
            text = t; textSize = 14f; setTextColor(Color.parseColor("#20283A"))
        }, LinearLayout.LayoutParams(0, ViewGroup.LayoutParams.WRAP_CONTENT, 1f))
        row.addView(Switch(this).apply {
            isChecked = Prefs.bool(this@SettingsActivity, key, def)
            setOnCheckedChangeListener { _, value -> Prefs.setBool(this@SettingsActivity, key, value) }
        })
        box.addView(row, LinearLayout.LayoutParams(ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT).apply {
            setMargins(0, dp(3), 0, dp(4))
        })
    }''')

old_entry_bg = 'background = GradientDrawable().apply { setColor(Color.parseColor("#F0F1F5")); cornerRadius = dp(14).toFloat() }'
new_entry_bg = 'background = GradientDrawable().apply { setColor(Color.WHITE); cornerRadius = dp(16).toFloat(); setStroke(dp(1), Color.parseColor("#E7EBF3")) }'
if old_entry_bg not in source:
    raise SystemExit("Navigation card background anchor missing")
source = source.replace(old_entry_bg, new_entry_bg, 1)

entry_listener = '''            setOnClickListener { startActivity(Intent(this@SettingsActivity, SettingsActivity::class.java).putExtra("page", page)) }'''
if entry_listener not in source:
    raise SystemExit("Navigation card click anchor missing")
source = source.replace(entry_listener, '            elevation = dp(2).toFloat()\n' + entry_listener, 1)

path.write_text(source, encoding="utf-8")
print("Applied modern card-based SettingsActivity styling.")
