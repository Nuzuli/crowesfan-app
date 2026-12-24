"""CrowesFan — fan tribute TIDAK RESMI The Black Crowes (Kivy) v0.1.0.

Diskografi + lagu terkenal + cerita singkat tiap album/lagu +
tombol "Dengarkan" yang membuka pencarian resmi YouTube/Spotify.
Audio asli TIDAK dibundel (hak cipta); tanpa lirik/logo/cover/foto.
Aplikasi gratis buatan penggemar, tidak berafiliasi dengan band.

Pelajaran Kivy yang dipatuhi:
- background_down adalah StringProperty: isi "" saja, bukan tuple.
- State tidak disimpan di self.x/self.y (properti Widget).
- Tanpa emoji/glyph eksotis (kotak kosong di font HP kelas bawah).
"""

import json
import os
import webbrowser

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView

from data import ABOUT, ALBUMS, SONGS, spotify_url, youtube_url

BLACK = (0.06, 0.05, 0.05, 1)
AMBER = (0.85, 0.64, 0.25, 1)
AMBER_DARK = (0.48, 0.35, 0.12, 1)
ROW = (0.14, 0.12, 0.11, 1)
WHITE = (1, 1, 1, 1)
DIM = (0.78, 0.75, 0.72, 1)


def _btn(text, color=ROW, height="64dp", font_size="16sp", halign="left"):
    btn = Button(
        text=text, font_size=font_size, color=WHITE, halign=halign,
        valign="middle", background_normal="", background_down="",
        background_color=color, size_hint_y=None, height=height,
    )
    btn.bind(width=lambda i, w: setattr(i, "text_size", (w - 24, None)))
    return btn


def _wrap_label(text, font_size="16sp", color=WHITE, bold=False):
    label = Label(text=text, font_size=font_size, color=color, bold=bold,
                  size_hint_y=None, halign="left", valign="top")
    label.bind(
        width=lambda i, w: setattr(i, "text_size", (w - 16, None)),
        texture_size=lambda i, s: setattr(i, "height", s[1] + 12),
    )
    return label


class CrowesFanApp(App):
    title = "CrowesFan"

    def build(self):
        self.favorites = self._load_favorites()
        self.current = None
        self.current_kind = None
        self.root_box = BoxLayout(orientation="vertical")
        self._show_home()
        return self.root_box

    # --- favorit (tersimpan lokal) ---
    def _fav_path(self):
        try:
            base = self.user_data_dir
        except Exception:
            base = os.getcwd()
        return os.path.join(base, "favorit.json")

    def _load_favorites(self):
        try:
            with open(self._fav_path(), encoding="utf-8") as fh:
                data = json.load(fh)
            return set(data) if isinstance(data, list) else set()
        except Exception:
            return set()

    def _save_favorites(self):
        try:
            with open(self._fav_path(), "w", encoding="utf-8") as fh:
                json.dump(sorted(self.favorites), fh)
        except Exception:
            pass

    # --- layar utama: diskografi + lagu terkenal ---
    def _show_home(self):
        self.root_box.clear_widgets()
        header = BoxLayout(orientation="vertical", size_hint_y=None,
                           height="110dp", padding=(12, 8))
        header.add_widget(_wrap_label("THE BLACK CROWES", "22sp",
                                      AMBER, bold=True))
        header.add_widget(_wrap_label(
            "Unofficial fan tribute - fan-made, tidak resmi, gratis",
            "14sp", DIM))
        header.add_widget(_wrap_label(
            "Ketuk album/lagu untuk cerita + dengarkan",
            "14sp", DIM))
        self.root_box.add_widget(header)

        panel = BoxLayout(orientation="vertical", spacing=6, padding=8,
                          size_hint_y=None)
        panel.bind(minimum_height=panel.setter("height"))

        panel.add_widget(_wrap_label("DISKOGRAFI", "18sp", AMBER,
                                     bold=True))
        self.album_buttons = []
        for idx, album in enumerate(ALBUMS):
            btn = _btn(f"{album['title']}\n     {album['year']}")
            btn.bind(on_release=lambda _b, i=idx: self._show_album(i))
            panel.add_widget(btn)
            self.album_buttons.append(btn)

        panel.add_widget(_wrap_label("LAGU TERKENAL", "18sp", AMBER,
                                     bold=True))
        self.song_buttons = []
        for idx, song in enumerate(SONGS):
            mark = "  [FAVORIT]" if song["title"] in self.favorites else ""
            btn = _btn(f"{idx + 1}. {song['title']}\n"
                       f"     {song['album']} ({song['year']}){mark}")
            btn.bind(on_release=lambda _b, i=idx: self._show_song(i))
            panel.add_widget(btn)
            self.song_buttons.append(btn)

        self.about_button = _btn("Tentang Band + Aplikasi Ini",
                                 AMBER_DARK, "56dp", "16sp",
                                 halign="center")
        self.about_button.bind(on_release=lambda _b: self._show_about())
        panel.add_widget(self.about_button)

        scroll = ScrollView()
        scroll.add_widget(panel)
        self.root_box.add_widget(scroll)
        self.root_box.add_widget(_wrap_label(
            "Tombol dengarkan membuka YouTube/Spotify resmi. "
            "Aplikasi ini tidak membundel audio atau lirik.",
            "12sp", DIM))

    # --- layar detail bersama ---
    def _show_detail(self, heading, subheading, story, listen_title,
                     fav_title=None):
        self.root_box.clear_widgets()
        panel = BoxLayout(orientation="vertical", spacing=8, padding=12,
                          size_hint_y=None)
        panel.bind(minimum_height=panel.setter("height"))
        panel.add_widget(_wrap_label(heading, "24sp", AMBER, bold=True))
        if subheading:
            panel.add_widget(_wrap_label(subheading, "16sp", DIM))
        panel.add_widget(_wrap_label(story, "17sp", WHITE))

        if listen_title:
            self.yt_button = _btn("Dengarkan di YouTube", AMBER_DARK,
                                  "56dp", "17sp", halign="center")
            self.yt_button.bind(
                on_release=lambda _b: webbrowser.open(
                    youtube_url(listen_title)))
            panel.add_widget(self.yt_button)

            self.sp_button = _btn("Dengarkan di Spotify", AMBER_DARK,
                                  "56dp", "17sp", halign="center")
            self.sp_button.bind(
                on_release=lambda _b: webbrowser.open(
                    spotify_url(listen_title)))
            panel.add_widget(self.sp_button)

        if fav_title:
            is_fav = fav_title in self.favorites
            self.fav_button = _btn(
                "Hapus dari Favorit" if is_fav else "Tandai Favorit",
                ROW, "52dp", "16sp", halign="center")
            self.fav_button.bind(on_release=lambda _b: self._toggle_fav())
            panel.add_widget(self.fav_button)

        self.back_button = _btn("Kembali ke Daftar", ROW, "52dp",
                                "16sp", halign="center")
        self.back_button.bind(on_release=lambda _b: self._show_home())
        panel.add_widget(self.back_button)

        scroll = ScrollView()
        scroll.add_widget(panel)
        self.root_box.add_widget(scroll)

    def _show_album(self, idx):
        album = ALBUMS[idx]
        self.current = idx
        self.current_kind = "album"
        self._show_detail(album["title"], f"Album - {album['year']}",
                          album["story"], album["title"])

    def _show_song(self, idx):
        song = SONGS[idx]
        self.current = idx
        self.current_kind = "song"
        self._show_detail(
            f"{idx + 1}. {song['title']}",
            f"{song['year']}\nAlbum: {song['album']}",
            song["story"], song["title"], fav_title=song["title"])

    def _show_about(self):
        self.current = None
        self.current_kind = "about"
        self._show_detail("Tentang", "Unofficial fan tribute",
                          ABOUT, None)

    def _toggle_fav(self):
        song = SONGS[self.current]
        if song["title"] in self.favorites:
            self.favorites.discard(song["title"])
            self.fav_button.text = "Tandai Favorit"
        else:
            self.favorites.add(song["title"])
            self.fav_button.text = "Hapus dari Favorit"
        self._save_favorites()


if __name__ == "__main__":
    CrowesFanApp().run()
