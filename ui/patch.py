import yaml,subprocess,shutil
steps=yaml.safe_load(open('.github/workflows/build.yml'))['jobs']['build']['steps']
subprocess.run(['bash','-e','-c',[s for s in steps if s.get('name')=='files'][0]['run']],check=True)
d='MyIPTV/app/src/main/java/com/example/iptv/'
home='''private fun lp(w: Int, h: Int, weight: Float = 0f) = LinearLayout.LayoutParams(w, h, weight).apply { setMargins(10, 10, 10, 10) }

private fun box(vertical: Boolean) = LinearLayout(this).apply {
    orientation = if (vertical) LinearLayout.VERTICAL else LinearLayout.HORIZONTAL
}

private fun label(t: String, size: Float, color: Int) = TextView(this).apply {
    text = t; textSize = size; setTextColor(color); gravity = Gravity.CENTER
}

private fun look(stroke: Int, bottom: String) = GradientDrawable(GradientDrawable.Orientation.TOP_BOTTOM,
    intArrayOf(Color.parseColor("#10252D"), Color.parseColor(bottom))).apply { cornerRadius = 16f; setStroke(4, stroke) }

private fun menu(icon: Int, name: String, click: () -> Unit): LinearLayout {
    val v = box(true)
    v.gravity = Gravity.CENTER
    val size = resources.displayMetrics.heightPixels / (if (name.isEmpty()) 14 else 8)
    v.addView(ImageView(this).apply { setImageDrawable(Icon(icon)) }, LinearLayout.LayoutParams(size, size))
    if (name.isNotEmpty()) v.addView(label(name, 17f, Color.WHITE))
    v.background = StateListDrawable().apply {
        addState(intArrayOf(android.R.attr.state_focused), look(Color.WHITE, "#B08A2E"))
        addState(intArrayOf(), look(Color.parseColor("#6B5524"), "#5C4A20"))
    }
    v.isFocusable = true; v.isClickable = true
    v.setOnClickListener { click() }
    return v
}

private fun showHome() {
    request++; back = null
    val root = box(true)
    root.layoutDirection = View.LAYOUT_DIRECTION_LTR
    root.setPadding(32, 16, 32, 16)
    root.setBackgroundColor(Color.parseColor("#08080B"))
    root.addView(label("\\u265B AMIR 4K", 28f, gold))
    root.addView(label(expiry, 14f, Color.LTGRAY))
    val body = box(false)
    val live = menu(0, "البث المباشر") { categories("live", null) }
    body.addView(live, lp(0, -1, 1.2f))
    val grid = box(true)
    val top = box(false)
    top.addView(menu(1, "الأفلام") { categories("movie", null) }, lp(0, -1, 1f))
    top.addView(menu(2, "المسلسلات") { categories("series", null) }, lp(0, -1, 1f))
    val bottom = box(false)
    bottom.addView(menu(3, "الرياضة") { categories("live", sport) }, lp(0, -1, 1f))
    bottom.addView(menu(4, "الحساب") { showLogin() }, lp(0, -1, 1f))
    grid.addView(top, LinearLayout.LayoutParams(-1, 0, 1f))
    grid.addView(bottom, LinearLayout.LayoutParams(-1, 0, 1f))
    body.addView(grid, LinearLayout.LayoutParams(0, -1, 2f))
    val side = box(true)
    side.addView(label("\\u265B\\nAMIR\\n4K", 34f, gold), lp(-1, 0, 2f))
    val tools = box(false)
    tools.addView(menu(5, "") {
        prefs.edit().putBoolean("hide", !hide).apply()
        Toast.makeText(this, "إخفاء محتوى الكبار: " + if (hide) "نعم" else "لا", Toast.LENGTH_SHORT).show()
    }, lp(0, -1, 1f))
    tools.addView(menu(6, "") { login() }, lp(0, -1, 1f))
    tools.addView(menu(7, "") { finish() }, lp(0, -1, 1f))
    side.addView(tools, LinearLayout.LayoutParams(-1, 0, 1f))
    body.addView(side, LinearLayout.LayoutParams(0, -1, 1.5f))
    root.addView(body, LinearLayout.LayoutParams(-1, 0, 1f))
    setContentView(root)
    live.requestFocus()
}
'''
p=d+'MainActivity.kt'; s=open(p).read()
a=s.index('    private fun showHome()'); b=s.index('    private fun showLogin()')
s=s[:a]+''.join(('    '+l).rstrip()+'\n' for l in home.split('\n'))+s[b:]
open(p,'w').write(s)
shutil.copy('ui/Icon.kt',d+'Icon.kt')
m='MyIPTV/app/src/main/AndroidManifest.xml'; x=open(m).read()
x=x.replace('<activity ','<activity android:screenOrientation="landscape" ');open(m,'w').write(x)
