"""Uji asap headless UI CrowesFan. Jalankan dari folder aplikasi:
xvfb-run -a python tests/smoke_ui.py
WAJIB lolos sebelum rilis (py_compile tidak menangkap error properti Kivy).
"""
import os
import sys
import traceback

sys.path.insert(0, os.getcwd())
from kivy.config import Config
Config.set("graphics", "headless", "1")
Config.set("graphics", "width", "420")
Config.set("graphics", "height", "800")

try:
    import main as m
    from data import ALBUMS, SONGS

    assert len(ALBUMS) == 11, len(ALBUMS)
    assert len(SONGS) == 14, len(SONGS)
    app = m.CrowesFanApp()
    root = app.build()
    assert len(app.album_buttons) == 11
    assert len(app.song_buttons) == 14
    assert "Shake Your Money Maker" in app.album_buttons[0].text
    assert "A Pound of Feathers" in app.album_buttons[10].text
    assert "Jealous Again" in app.song_buttons[0].text
    assert "Wanting and Waiting" in app.song_buttons[13].text
    print("DAFTAR OK: 11 album + 14 lagu")

    # Ketuk album 1 -> detail album
    app.album_buttons[0].dispatch("on_release")
    assert app.current_kind == "album" and app.current == 0
    assert "YouTube" in app.yt_button.text
    print("DETAIL ALBUM OK")

    # Tombol dengarkan membuka URL pencarian resmi (ditangkap, tidak dibuka)
    opened = []
    m.webbrowser.open = lambda url: opened.append(url)
    app.yt_button.dispatch("on_release")
    app.sp_button.dispatch("on_release")
    assert opened[0].startswith("https://www.youtube.com/results?"), opened
    assert "Black+Crowes" in opened[0] and "Shake" in opened[0], opened
    assert opened[1].startswith("https://open.spotify.com/search/"), opened
    print("TOMBOL DENGARKAN OK:", opened[0][:60])

    # Kembali -> lagu terkenal pertama -> detail + favorit dua arah
    app.back_button.dispatch("on_release")
    assert len(app.song_buttons) == 14
    app.song_buttons[2].dispatch("on_release")  # She Talks to Angels
    assert app.current_kind == "song" and app.current == 2
    before = "She Talks to Angels" in app.favorites
    app.fav_button.dispatch("on_release")
    assert ("She Talks to Angels" in app.favorites) != before
    app.fav_button.dispatch("on_release")
    assert ("She Talks to Angels" in app.favorites) == before
    print("DETAIL LAGU + FAVORIT OK")

    # Tentang: label tidak resmi tampil
    app.back_button.dispatch("on_release")
    app.about_button.dispatch("on_release")
    assert app.current_kind == "about"
    print("TENTANG OK")

    # Screenshot headless daftar untuk verifikasi layout
    app.back_button.dispatch("on_release")
    from kivy.base import EventLoop
    from kivy.core.window import Window
    Window.add_widget(root)
    for _ in range(10):
        EventLoop.idle()
    Window.screenshot(name="screenshot-daftar.png")
    print("SCREENSHOT OK")
except Exception:
    traceback.print_exc()
    print("SMOKE FAIL")
    sys.exit(1)
print("SMOKE OK")
