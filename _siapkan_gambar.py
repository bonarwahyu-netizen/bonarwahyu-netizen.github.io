# -*- coding: utf-8 -*-
"""Salin + perkecil gambar portofolio ke assets/ (JPG agar repo ringan)."""
import os
from PIL import Image

DST = r"D:\AI\portofolio_byakta\assets"
os.makedirs(DST, exist_ok=True)

def salin(src, nama, lebar=760):
    if not os.path.exists(src):
        print("LEWAT (tidak ada):", src); return
    im = Image.open(src).convert("RGB")
    if im.width > lebar:
        im = im.resize((lebar, int(im.height * lebar / im.width)), Image.LANCZOS)
    im.save(os.path.join(DST, nama), quality=82)
    print("OK", nama, im.size)

B = r"D:\AI\projects\game_anak\byakta_jejak\assets\store"
salin(os.path.join(B, "screenshot_menu.png"), "byakta_menu.jpg")
salin(os.path.join(B, "screenshot_labirin.png"), "byakta_labirin.jpg")
salin(os.path.join(B, "screenshot_kereta.png"), "byakta_kereta.jpg")
salin(os.path.join(B, "screenshot_balon.png"), "byakta_balon.jpg")
salin(r"D:\AI\projects\game_anak\kebun_kecil\assets\store\feature_1024x500.png", "kebun_feature.jpg", 1024)
salin(r"D:\AI\projects\game_anak\kebun_kecil\assets\store\icon_512.png", "kebun_icon.png")
salin(r"D:\AI\game_matematika_anak\rilis_playstore\shot_menu.png", "matematika_menu.jpg")
salin(r"D:\AI\game_matematika_anak\rilis_playstore\shot_telur4.png", "matematika_telur.jpg")
salin(r"D:\AI\game_matematika_anak\rilis_playstore\shot_balon4.png", "matematika_balon.jpg")
salin(r"D:\AI\game_matematika_anak\rilis_playstore\feature_graphic_1024x500.png", "matematika_feature.jpg", 1024)
print("selesai")
