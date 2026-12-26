package com.example.iptv

import android.graphics.*
import android.graphics.drawable.Drawable

class Icon(private val kind: Int) : Drawable() {
    private val p = Paint(Paint.ANTI_ALIAS_FLAG).apply {
        color = Color.parseColor("#E8B64C"); style = Paint.Style.STROKE; strokeWidth = 6f; strokeCap = Paint.Cap.ROUND
    }

    override fun draw(c: Canvas) {
        c.save()
        c.translate(bounds.left.toFloat(), bounds.top.toFloat())
        c.scale(bounds.width() / 100f, bounds.height() / 100f)
        fun line(a: Int, b: Int, x: Int, y: Int) = c.drawLine(a.toFloat(), b.toFloat(), x.toFloat(), y.toFloat(), p)
        fun rect(a: Int, b: Int, x: Int, y: Int) = c.drawRoundRect(RectF(a.toFloat(), b.toFloat(), x.toFloat(), y.toFloat()), 8f, 8f, p)
        fun ring(x: Int, y: Int, r: Int) = c.drawCircle(x.toFloat(), y.toFloat(), r.toFloat(), p)
        when (kind) {
            0 -> { rect(8, 22, 92, 76); line(32, 90, 68, 90); line(30, 6, 50, 22); line(70, 6, 50, 22) }
            1 -> { ring(50, 50, 42); ring(50, 28, 9); ring(50, 72, 9); ring(28, 50, 9); ring(72, 50, 9) }
            2 -> { rect(10, 18, 90, 82); line(42, 36, 66, 50); line(66, 50, 42, 64); line(42, 64, 42, 36) }
            3 -> { ring(50, 50, 40); ring(50, 50, 14); line(50, 10, 50, 36); line(50, 64, 50, 90) }
            4 -> { ring(50, 32, 18); c.drawArc(RectF(18f, 56f, 82f, 120f), 180f, 180f, false, p) }
            5 -> { ring(50, 50, 16); ring(50, 50, 32); line(50, 6, 50, 18); line(50, 82, 50, 94); line(6, 50, 18, 50); line(82, 50, 94, 50) }
            6 -> { c.drawArc(RectF(16f, 16f, 84f, 84f), -60f, 300f, false, p); line(67, 21, 68, 4); line(67, 21, 84, 25) }
            else -> { line(50, 8, 50, 48); c.drawArc(RectF(14f, 18f, 86f, 90f), -55f, 290f, false, p) }
        }
        c.restore()
    }

    override fun setAlpha(alpha: Int) { p.alpha = alpha }
    override fun setColorFilter(filter: ColorFilter?) { p.colorFilter = filter }
    @Deprecated("Deprecated in Java")
    override fun getOpacity() = PixelFormat.TRANSLUCENT
}
