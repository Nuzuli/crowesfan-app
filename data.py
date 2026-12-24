"""Data diskografi + lagu terkenal The Black Crowes untuk CrowesFan v0.1.0.

Cerita singkat ditulis sendiri dalam bahasa Indonesia. Tanpa lirik,
tanpa logo, tanpa cover album, tanpa foto personel: tombol dengarkan
membuka pencarian resmi YouTube/Spotify. Aplikasi fan tribute TIDAK
RESMI, tidak berafiliasi dengan band atau labelnya.
"""

from urllib.parse import quote_plus

BAND = "The Black Crowes"

ABOUT = (
    "The Black Crowes adalah band southern rock dari Atlanta, Georgia, "
    "dibentuk tahun 1984 oleh kakak-beradik Chris Robinson (vokal) dan "
    "Rich Robinson (gitar). Musik mereka memadukan blues rock, soul, "
    "dan gospel dengan rasa rock tahun 70-an. Setelah beberapa kali "
    "bubar dan kembali, kakak-beradik Robinson reuni pada 2019 dan "
    "band ini masih merilis album sampai sekarang.\n\n"
    "Aplikasi ini fan tribute TIDAK RESMI buatan penggemar, gratis, "
    "dan tidak berafiliasi dengan The Black Crowes atau labelnya. "
    "Tidak ada audio, lirik, logo, atau cover album di dalamnya; "
    "tombol dengarkan membuka YouTube/Spotify resmi."
)

ALBUMS = [
    {
        "title": "Shake Your Money Maker",
        "year": 1990,
        "story": (
            "Album debut yang langsung meledak. Di era hair metal dan "
            "pop, lima anak muda Atlanta ini justru memainkan blues rock "
            "mentah ala tahun 70-an, dan publik menyambutnya sebagai "
            "napas segar. Album ini terjual jutaan kopi di Amerika."
        ),
    },
    {
        "title": "The Southern Harmony and Musical Companion",
        "year": 1992,
        "story": (
            "Album kedua yang mencapai nomor satu tangga album Amerika. "
            "Suara organ, backing vocal gospel, dan gitar Rich Robinson "
            "membuatnya sering disebut karya terbaik mereka. Hampir "
            "semua lagu terkenalnya ada di sini."
        ),
    },
    {
        "title": "Amorica",
        "year": 1994,
        "story": (
            "Album yang lebih gelap, funky, dan berani bereksperimen. "
            "Sampul aslinya sempat menimbulkan kontroversi di toko-toko "
            "Amerika sampai harus diganti versi polos. Di balik itu, "
            "isinya termasuk yang paling kaya musikalitas."
        ),
    },
    {
        "title": "Three Snakes and One Charm",
        "year": 1996,
        "story": (
            "Direkam dengan pendekatan lebih longgar dan psikedelik. "
            "Penjualannya tidak setinggi dua album pertama, tapi "
            "penggemar lama menyayangi album ini karena rasa live dan "
            "jujurnya."
        ),
    },
    {
        "title": "By Your Side",
        "year": 1999,
        "story": (
            "Setelah berganti label dan personel, mereka kembali ke "
            "rock and roll yang lurus dan ceria. Album ini terasa "
            "seperti usaha menyalakan lagi api album debut dengan "
            "energi baru."
        ),
    },
    {
        "title": "Lions",
        "year": 2001,
        "story": (
            "Album yang lebih berat dan modern untuk ukuran mereka, "
            "diproduseri Don Was. Tidak lama setelah tur album ini, "
            "band mengumumkan hiatus dan kakak-beradik Robinson "
            "berjalan sendiri-sendiri."
        ),
    },
    {
        "title": "Warpaint",
        "year": 2008,
        "story": (
            "Album pertama setelah reuni pertengahan 2000-an, direkam "
            "dengan gitaris Luther Dickinson. Rasanya dewasa dan "
            "membumi, seperti band yang berdamai dengan umurnya."
        ),
    },
    {
        "title": "Before the Frost...Until the Freeze",
        "year": 2009,
        "story": (
            "Direkam langsung di depan penonton undangan di sebuah "
            "lumbung di Woodstock. Album ganda ini menangkap kekuatan "
            "terbesar mereka: bermain live bersama tanpa banyak "
            "polesan studio."
        ),
    },
    {
        "title": "Croweology",
        "year": 2010,
        "story": (
            "Lagu-lagu lama direkam ulang dalam versi akustik yang "
            "hangat. Sebagian sumber menghitungnya album studio, "
            "sebagian menganggapnya album akustik/greatest hits; yang "
            "jelas, ini cara enak mendengar ulang lagu klasik mereka "
            "dengan rasa berbeda."
        ),
    },
    {
        "title": "Happiness Bastards",
        "year": 2024,
        "story": (
            "Album studio pertama setelah reuni 2019, dan yang pertama "
            "dalam 15 tahun. Chris dan Rich Robinson kembali menulis "
            "bersama, hasilnya rock southern yang ringkas dan percaya "
            "diri."
        ),
    },
    {
        "title": "A Pound of Feathers",
        "year": 2026,
        "story": (
            "Album terbaru mereka, membuktikan reuni ini bukan sekadar "
            "nostalgia tur. Empat dekade sejak dibentuk di Atlanta, "
            "kakak-beradik Robinson masih merilis karya baru."
        ),
    },
]

SONGS = [
    {
        "title": "Jealous Again",
        "year": 1990,
        "album": "Shake Your Money Maker",
        "story": (
            "Single pertama yang memperkenalkan mereka ke radio rock. "
            "Riff gitarnya langsung menempel dan vokal Chris Robinson "
            "terdengar seperti penyanyi blues tua di badan anak muda."
        ),
    },
    {
        "title": "Twice as Hard",
        "year": 1990,
        "album": "Shake Your Money Maker",
        "story": (
            "Lagu pembuka album debut, tentang cinta yang makin berat "
            "dijalani. Hentakan drum dan gitar slide-nya jadi cetak "
            "biru suara awal The Black Crowes."
        ),
    },
    {
        "title": "She Talks to Angels",
        "year": 1990,
        "album": "Shake Your Money Maker",
        "story": (
            "Balada akustik paling terkenal mereka, tentang seorang "
            "perempuan yang bergulat dengan kecanduan. Ditulis Chris "
            "Robinson saat masih remaja, lagu ini masih jadi momen "
            "paling hening di konser mereka."
        ),
    },
    {
        "title": "Hard to Handle",
        "year": 1990,
        "album": "Shake Your Money Maker",
        "story": (
            "Cover lagu Otis Redding yang mereka buat jadi milik "
            "sendiri. Versi ini yang membawa nama mereka ke tangga "
            "lagu pop Amerika dan memperkenalkan southern rock ke "
            "generasi baru."
        ),
    },
    {
        "title": "Remedy",
        "year": 1992,
        "album": "The Southern Harmony and Musical Companion",
        "story": (
            "Lagu andalan album kedua dengan groove funk dan backing "
            "vocal gospel. Di radio rock Amerika lagu ini bertahan "
            "lama di posisi atas dan jadi lagu wajib mereka."
        ),
    },
    {
        "title": "Sting Me",
        "year": 1992,
        "album": "The Southern Harmony and Musical Companion",
        "story": (
            "Pembuka album yang langsung menghentak. Gitar Rich "
            "Robinson dan organ Eddie Harsch saling sahut, contoh "
            "terbaik chemistry band ini di masa puncaknya."
        ),
    },
    {
        "title": "Thorn in My Pride",
        "year": 1992,
        "album": "The Southern Harmony and Musical Companion",
        "story": (
            "Balada panjang yang pelan-pelan membesar sampai solo "
            "gitar yang emosional. Banyak penggemar menyebutnya lagu "
            "terbaik The Black Crowes sepanjang masa."
        ),
    },
    {
        "title": "Hotel Illness",
        "year": 1992,
        "album": "The Southern Harmony and Musical Companion",
        "story": (
            "Lagu cepat tentang lelahnya hidup berpindah hotel saat "
            "tur. Energinya mentah dan langsung, favorit penonton "
            "konser sampai sekarang."
        ),
    },
    {
        "title": "Sometimes Salvation",
        "year": 1992,
        "album": "The Southern Harmony and Musical Companion",
        "story": (
            "Balada soul yang gelap dengan vokal Chris yang meratap. "
            "Lagu ini menunjukkan sisi gospel dan blues mereka yang "
            "paling dalam."
        ),
    },
    {
        "title": "A Conspiracy",
        "year": 1994,
        "album": "Amorica",
        "story": (
            "Single utama Amorica yang funky dan sedikit psikedelik. "
            "Lagu ini menandai keberanian mereka menjauh dari formula "
            "album pertama."
        ),
    },
    {
        "title": "Wiser Time",
        "year": 1994,
        "album": "Amorica",
        "story": (
            "Lagu penutup Amorica yang panjang dan melankolis, "
            "tentang perjalanan dan penyesalan. Sering disebut salah "
            "satu lagu terdalam yang pernah mereka tulis."
        ),
    },
    {
        "title": "Good Friday",
        "year": 1996,
        "album": "Three Snakes and One Charm",
        "story": (
            "Balada akustik yang lembut dari album ketiga. Di tengah "
            "album yang psikedelik, lagu ini jadi tempat beristirahat "
            "yang hangat."
        ),
    },
    {
        "title": "Soul Singing",
        "year": 2001,
        "album": "Lions",
        "story": (
            "Lagu ceria penuh backing vocal dari era Lions. Judulnya "
            "merangkum misi band ini sejak awal: menyanyikan soul "
            "dengan gitar rock."
        ),
    },
    {
        "title": "Wanting and Waiting",
        "year": 2024,
        "album": "Happiness Bastards",
        "story": (
            "Single pembuka era reuni, membuktikan suara mereka tidak "
            "berubah setelah 15 tahun tanpa album studio. Riff-nya "
            "klasik Crowes, vokalnya tetap berapi-api."
        ),
    },
]


def youtube_url(title):
    query = quote_plus(f"{BAND} {title} official")
    return f"https://www.youtube.com/results?search_query={query}"


def spotify_url(title):
    query = quote_plus(f"{BAND} {title}")
    return f"https://open.spotify.com/search/{query}"
