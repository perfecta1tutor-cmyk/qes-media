"""Backgrounds for vertical story Shorts (1080x1920)."""
import math, random
import cairo
from chars2d import *

def wall(cr, c1, c2): vgrad(cr, 0, 0, VW, VH, h(c1), h(c2))

def office_pantry(cr, t, alert=True, evening=False):
    wall(cr, "E3E8EC", "C9D3DA")
    # window right
    wx, wy = 700, 380
    rrect(cr, wx - 12, wy - 12, 344, 444, 10, h("5F6B78"))
    vgrad(cr, wx, wy, 320, 420, h("F6C98A") if evening else h("BFE0F5"), h("F29C6B") if evening else h("E6F3FB"))
    for i in range(4):  # city blocks
        bx = wx + 20 + i * 75; bh = 120 + (i * 53) % 140
        rect(cr, bx, wy + 420 - bh, 60, bh, h("3B4A66") if evening else h("9FB3C8"), 0.8)
    line(cr, [(wx + 160, wy), (wx + 160, wy + 420)], h("5F6B78"), 10)
    # TV left with alert
    tx, ty = 70, 420
    rrect(cr, tx - 14, ty - 14, 468, 288, 14, h("15181F"))
    rect(cr, tx, ty, 440, 260, h("D7E1EA"))
    if alert:
        rect(cr, tx, ty, 440, 64, h("C0453A"))
    # counter
    rect(cr, 0, 1380, VW, 60, h("E9ECEF")); rect(cr, 0, 1440, VW, 480, h("8C9AA8"))
    for i in range(4): rect(cr, 20 + i * 270, 1480, 240, 380, h("7D8B99")); rect(cr, 120 + i * 270, 1500, 40, 10, h("C0C8D0"))
    # mug + lunchbox
    rrect(cr, 820, 1300, 190, 90, 18, h("E0703A")); rrect(cr, 810, 1288, 210, 26, 10, h("F29A55"))
    rrect(cr, 90, 1310, 80, 80, 12, h("FFFFFF")); ellipse(cr, 182, 1345, 18, 22, h("FFFFFF"), 1, False, 8)
    return (tx, ty)

def tv_text(d, F, PB, PM, tx, ty, s=1.0, ox=0, oy=0):
    pass

def home_window(cr, t):
    wall(cr, "F3E6C9", "E3CFA6")
    wx, wy, ww, wh = 180, 260, 720, 900
    glow(cr, wx + ww / 2, wy + wh / 2, 700, h("FFF1C2"), 0.6)
    rect(cr, wx, wy, ww, wh, h("FFF6D8"))
    vgrad(cr, wx, wy, ww, wh, h("CFE9F7"), h("FFF3D1"))
    for i in range(3):  # soft clouds
        cx = wx + ((t * 12 + i * 260) % (ww + 200)) - 100
        ellipse(cr, cx, wy + 160 + i * 110, 90, 34, h("FFFFFF"), 0.8)
    line(cr, [(wx + ww / 2, wy), (wx + ww / 2, wy + wh)], h("FFFFFF"), 18)
    line(cr, [(wx, wy + wh / 2), (wx + ww, wy + wh / 2)], h("FFFFFF"), 18)
    rrect(cr, wx - 14, wy - 14, ww + 28, wh + 28, 6, h("FFFFFF"), 1, False, 22)
    # curtains
    for sx in (wx - 120, wx + ww - 20):
        cr.new_path(); cr.move_to(sx, wy - 60); cr.curve_to(sx + 70, wy + 300, sx + 20, wy + 700, sx + 60, wy + wh + 80)
        cr.line_to(sx + 140, wy + wh + 80); cr.curve_to(sx + 110, wy + 600, sx + 150, wy + 300, sx + 140, wy - 60); cr.close_path()
        col(cr, h("E7B9A0")); cr.fill()
    # sill + plants
    rect(cr, wx - 40, wy + wh, ww + 80, 40, h("FFFFFF"))
    for i, cx in enumerate((wx + 90, wx + ww / 2, wx + ww - 90)):
        sw_ = math.sin(t * 1.5 + i) * 4
        for k in range(5):
            a = -1.2 + k * 0.6
            ellipse(cr, cx + math.sin(a) * 55 + sw_, wy + wh - 110 - math.cos(a) * 30, 34, 56, h("4E9A5A") if k % 2 else h("5FB06A"))
        rrect(cr, cx - 55, wy + wh - 90, 110, 95, 10, h("C8643C"))
    # light rays
    for i in range(4):
        cr.new_path(); x0 = wx + 120 + i * 160
        cr.move_to(x0, wy); cr.line_to(x0 + 60, wy); cr.line_to(x0 + 260, VH); cr.line_to(x0 + 120, VH); cr.close_path()
        col(cr, h("FFF6D8"), 0.10 + 0.04 * math.sin(t + i)); cr.fill()
    rect(cr, 0, 1500, VW, 420, h("C9A97E"))

def prayer_room(cr, t):
    wall(cr, "E8DCC2", "D6C29E")
    wx, wy = 600, 300
    rect(cr, wx, wy, 380, 560, h("FFE7B0"))
    glow(cr, wx + 190, wy + 280, 520, h("FFE7B0"), 0.45)
    line(cr, [(wx + 190, wy), (wx + 190, wy + 560)], h("7A5A3C"), 14); line(cr, [(wx, wy + 280), (wx + 380, wy + 280)], h("7A5A3C"), 14)
    rrect(cr, wx - 10, wy - 10, 400, 580, 4, h("7A5A3C"), 1, False, 20)
    # shelf with books
    rect(cr, 80, 560, 320, 18, h("8A6A48"))
    for i, c in enumerate(("1F5E4A", "7A2E2E", "2E3F7A", "1F5E4A", "C9A24A")):
        rect(cr, 100 + i * 52, 430, 42, 130, h(c))
    # carpet + prayer mat
    rect(cr, 0, 1450, VW, 470, h("9C7B5B"))
    cr.new_path(); cr.move_to(180, 1920); cr.line_to(330, 1480); cr.line_to(750, 1480); cr.line_to(900, 1920); cr.close_path()
    col(cr, h("1F5E4A")); cr.fill_preserve(); col(cr, h("C9A24A")); cr.set_line_width(14); cr.stroke()
    # light rays
    for i in range(3):
        cr.new_path(); x0 = wx + 40 + i * 110
        cr.move_to(x0, wy + 40); cr.line_to(x0 + 50, wy + 40); cr.line_to(x0 - 200, VH); cr.line_to(x0 - 330, VH); cr.close_path()
        col(cr, h("FFF3D1"), 0.10 + 0.03 * math.sin(t * 0.8 + i)); cr.fill()
