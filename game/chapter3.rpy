init python:
    def countdown(st, at, length=25.0):
        remaining = max(0.0, length - st)
        return Text("%.1f" % remaining, color="#ff4444", size=40, bold=True), 0.1

default quiz_score_c3    = 0
default fase1_benar_c3   = 0
default fase2_benar_c3   = 0
default fase3_benar_c3   = 0
default boss_hp_c3       = 3
default boss_attempts_c3 = 0

## ── Karakter ────────────────────────────────────────────────
define k  = Character("Kreswara",  color="#5bc8ff")
define a  = Character("AS-LEEN",   color="#c3b1e1")
define sk = Character("Sengkuni",  color="#9933ff")

## ── ekspresi karakter ──────────────────────────────────────────────────
image k_normal:
    im.Scale("images/kreswara/kreswara_normal.png", 750, 1500)
image k_smile:
    im.Scale("images/kreswara/kreswara_smile.png", 750, 1500)
image k_talk:
    im.Scale("images/kreswara/kreswara_talk.png", 750, 1500)
image k_angry:
    im.Scale("images/kreswara/kreswara_angry.png", 750, 1500)
image k_angrytalk:
    im.Scale("images/kreswara/kreswara_angrytalk.png", 750, 1500)
image k_think:
    im.Scale("images/kreswara/kreswara_thinking.png", 750, 1500)

image a_normal:
    im.Scale("images/asleen/asleen_normal.png", 850, 1600)
image a_smile:
    im.Scale("images/asleen/asleen_smile.png", 850, 1600)
image a_talk:
    im.Scale("images/asleen/asleen_talk.png", 850, 1600)
image a_poisoned:
    im.Scale("images/asleen/asleen_poisoned.png", 850, 1600)
image a_poisoned_talk:
    im.Scale("images/asleen/asleen_poisoned_talk.png", 850, 1600)

image sk_normal:
    im.Scale("images/BOSS/Sengkuni/sengkuni_normal.png", 750, 1600)
image sk_talk:
    im.Scale("images/BOSS/Sengkuni/sengkuni_talk.png", 750, 1600)

## ── Background Umum
image bg_black_white              = im.Scale("images/BG/black and white version .png", 1920, 1080)
image bg_panggung_dimensi_lain    = im.Scale("images/BG/panggung wayang + dimensi lain .png", 1920, 1080)

## ── Background Baru Chapter 3 (images/BG/chapter 3/) ────────
image bg_c3_new_kamboja        = im.Scale("images/BG/chapter 3/bg ruangan buntu bunga kamboja .png", 1920, 1080)
image bg_c3_new_lorong_pintu   = im.Scale("images/BG/chapter 3/pintu terbuka lebar .png", 1920, 1080)
image bg_c3_new_lawan_sengkuni = im.Scale("images/BG/chapter 3/bg polos wara bertemu dan melawan sengkuni .png", 1920, 1080)
image bg_c3_new_asleen_racun   = im.Scale("images/BG/chapter 3/bg ketika as-leen kena racun .png", 1920, 1080)
image bg_c3_new_topang_asleen  = im.Scale("images/BG/chapter 3/bg polos menopang tubuh as-leen .png", 1920, 1080)

## ── Background Khusus Chapter 3 (images/background khusus chapter3/) ──
image bg_c3_roh_kamboja    = im.Scale("images/background khusus chapter3/kreswara berada di ruangan buntu dan melihat beberapa roh data kecil dengan lantai bunga kamboja .png", 1920, 1080)
image bg_c3_lorong_pintu   = im.Scale("images/background khusus chapter3/kreswara dan as-leen berjalan menyusuri lorong hingga diujung bertemu pintu besar yang sudah terbuka lebar.png", 1920, 1080)
image bg_c3_jarum_retak    = im.Scale("images/background khusus chapter3/setelah masuk dinding ruangan tibatiba retak ribuan jarum melesat seperti hujan pecahan kaca.png", 1920, 1080)
image bg_c3_asleen_racun   = im.Scale("images/background khusus chapter3/As-leen terkena racun setelah menahan jarum yang akan mengenai kreswara.png", 1920, 1080)
image bg_c3_bertemu_sengkuni = im.Scale("images/background khusus chapter3/kreswara bertemu sengkuni.png", 1920, 1080)
image bg_c3_sengkuni_hantam  = im.Scale("images/background khusus chapter3/sengkuni menghantam kreswara.png", 1920, 1080)
image bg_c3_wara_serang    = im.Scale("images/background khusus chapter3/kreswara menyerang sengkuni.png", 1920, 1080)
image bg_c3_sengkuni_kalah = im.Scale("images/background khusus chapter3/kreswara mengalahkan Sengkuni.png", 1920, 1080)
image bg_c3_gendong        = im.Scale("images/background khusus chapter3/kreswara menggendong as-leen setelah terkena racun .png", 1920, 1080)
image bg_c3_pintu_tutup_1  = im.Scale("images/background khusus chapter3/pintu besar mulai tertutup sendiri yang menandakan wara dan as-leen sudah terjebak.png", 1920, 1080)
image bg_c3_pintu_tutup_2  = im.Scale("images/background khusus chapter3/pintu besar mulai tertutup sendiri yang menandakan wara dan as-leen sudah terjebak  (1).png", 1920, 1080)
image bg_c3_topang_asleen  = im.Scale("images/background khusus chapter3/Kreswara menopang tubuh As-leen sambil menatapnya.png", 1920, 1080)

## ── Effect ──────────────────────────────────────────────────
image effect_1 = Movie(play="images/EFFECT/1.webm", loop=True, size=(1920, 3413))
image effect_3 = Movie(play="images/EFFECT/3.webm", loop=True, size=(1920, 3413))
image effect_8 = Movie(play="images/EFFECT/8.webm", loop=True, size=(1920, 3413))

## ── Screen UI ────────────────────────────────────────────────

screen soal_panel(nomor="1", tema="", kode="", pertanyaan=""):
    add "#000000aa"
    frame:
        xalign 0.5
        yalign 0.3
        xsize 820
        xpadding 36
        ypadding 30
        background Frame("#111318ee", 12, 12)
        vbox:
            spacing 20
            xfill True
            vbox:
                spacing 6
                xfill True
                hbox:
                    spacing 10
                    xfill True
                    text "⚔ SERANGAN DATA":
                        size 12
                        color "#c8a96e"
                        kerning 3.0
                        yalign 0.5
                    text "#[nomor]":
                        size 12
                        color "#c8a96e"
                        bold True
                        yalign 0.5
                text "[tema]":
                    size 22
                    color "#f5ead8"
                    bold True
                frame:
                    background "#c8a96e55"
                    xfill True
                    ysize 1
            if kode != "":
                frame:
                    background "#0d1117"
                    xfill True
                    xpadding 18
                    ypadding 14
                    left_margin 0
                    text "[kode]":
                        size 18
                        color "#79c0ff"
                        font "gui/font/SourceCodePro-Regular.ttf"
                        line_spacing 8
            text "[pertanyaan]":
                size 19
                color "#e0e0e0"
                xalign 0.5
                text_align 0.5
                line_spacing 4

screen soal_cadangan_panel(nomor="C1", tema="", kode="", pertanyaan=""):
    add "#000000cc"
    frame:
        xalign 0.5
        yalign 0.3
        xsize 820
        xpadding 36
        ypadding 30
        background Frame("#1a1130ee", 12, 12)
        vbox:
            spacing 20
            xfill True
            vbox:
                spacing 6
                xfill True
                hbox:
                    spacing 10
                    xfill True
                    text "🛡 SOAL CADANGAN":
                        size 12
                        color "#a96ec8"
                        kerning 3.0
                        yalign 0.5
                    text "#[nomor]":
                        size 12
                        color "#a96ec8"
                        bold True
                        yalign 0.5
                text "[tema]":
                    size 22
                    color "#f5ead8"
                    bold True
                frame:
                    background "#a96ec855"
                    xfill True
                    ysize 1
            if kode != "":
                frame:
                    background "#0d1117"
                    xfill True
                    xpadding 18
                    ypadding 14
                    left_margin 0
                    text "[kode]":
                        size 18
                        color "#79c0ff"
                        font "gui/font/SourceCodePro-Regular.ttf"
                        line_spacing 8
            text "[pertanyaan]":
                size 19
                color "#e0e0e0"
                xalign 0.5
                text_align 0.5
                line_spacing 4

screen feedback_screen(result="berhasil"):
    add "images/ASSET/FEEDBACK VISUAL/[result].png" xalign 0.5 yalign 0.5 zoom 0.55
    timer 1.5 action Hide("feedback_screen")

screen timer_screen_c3(length=10.0):
    timer length action Jump("waktu_habis_boss_c3")
    add DynamicDisplayable(countdown, length=length) xalign 0.92 yalign 0.05

screen radar_roh_screen(level=0):
    $ img_radar = "images/ASSET/RADAR ROH/radar roh #%s.png" % level
    add img_radar at efek_kedip_radar
    timer 1.5 action Hide("radar_roh_screen")

screen state_roh_screen(state="tenang"):
    $ img_state = "images/ASSET/STATE ROH/%s.png" % state
    add img_state at efek_kedip_state
    timer 1.5 action Hide("state_roh_screen")

screen kalah_boss_screen():
    add "images/BG/chapter 3/bg polos wara bertemu dan melawan sengkuni .png" zoom 1.0 at kalah_fadein

    vbox:
        xalign 0.5 yalign 0.45 spacing 50
        at kalah_title_in

        text "Kamu Kalah..." size 52 color "#ff4444" xalign 0.5

        text "Sengkuni berhasil mengalahkanmu kali ini." size 24 color "#cccccc" xalign 0.5

        hbox:
            xalign 0.5 spacing 60

            ## Restart: kembali ke fase 3 boss fight
            imagebutton:
                idle  "images/ASSET/KALAH BOSS MENU/button_restart.png"
                hover "images/ASSET/KALAH BOSS MENU/button_restart.png"
                at transform:
                    zoom 0.5
                action Return("restart")

            ## Main Menu: kembali ke main menu game
            imagebutton:
                idle  "images/ASSET/KALAH BOSS MENU/button_kembali ke menu.png"
                hover "images/ASSET/KALAH BOSS MENU/button_kembali ke menu.png"
                at transform:
                    zoom 0.5
                action Return("menu")

## ============================================================
##  LABEL UTAMA CHAPTER 3
## ============================================================

label chapter3_full:

    $ quiz_score_c3  = 0
    $ fase1_benar_c3 = 0
    $ fase2_benar_c3 = 0
    $ fase3_benar_c3 = 0
    $ boss_hp_c3     = 3

    ## ── OPENING: Ruangan Kosong ─────────────────────────────
    scene bg_black_white with fade

    $ _skipping = False
    nr "Setelah cukup beristirahat, mereka pun melanjutkan perjalanan."
    nr "Mereka perlahan berjalan menuju sebuah ruangan."
    $ renpy.pause(1.1, hard=True)
    $ _skipping = True    

    play music "audio/mixing dan mastering/chapter 3/(1) OPENING_SCENE__RUANGAN_KOSONG__BUNGA_KAMBOJA_BERMEKARAN.mp3" fadein 2.0
    play sound "audio/sfx/chapter 3/1.suara Empty room ambienceEmpty room ambience.mp3" loop
    scene bg_c3_roh_kamboja with fade

    k "ruangan ini buntu, dan tidak ada apa apa disini."
 
    a "iya kau benar……{w=0.3} hanya ruangan kosong"

    nr "Namun setelah beberapa saat, mereka berdua mengamati seluruh ruangan tersebut."
    nr "Lalu, melihat beberapa  roh roh data kecil."

    scene bg_c3_new_kamboja with fade
    play sound "audio/sfx/chapter 3/2.suara Ethereal sparkle.mp3"

    show k_talk at Position(xalign=0.5, yalign=0.3), bicara_santai with dissolve
    k "as-leen liat,{w=0.3} ada beberapa roh data kecil"
    hide k_talk

    show a_talk at Position(xalign=0.5, yalign=0.3), bicara_santai with dissolve
    a "pengamatan yang sangat luar biasa….{w=0.5} darimana kau mempelajari itu wara?"
    hide a_talk

    show k_talk at Position(xalign=0.5, yalign=0.3), bicara_santai with dissolve
    k "hanya beberapa kebiasaan yang tidak akan pernah hilang……"
    hide k_talk

    nr "Wara dan As-leen pun menyerap roh-roh data kecil itu."
    play sound "audio/sfx/chapter 3/3.suara Data absorb.mp3"
    nr "Lalu setelah wara melihat itu semua,"
    nr "ia menyadari bahwa roh-roh tersebut dulunya adalah manusia seperti pada umumnya."
    nr "Namun takdir menutup waktu mereka,"
    nr "pada akhirnya dikenang dan abadi dalam lembaran kertas."

    nr "(wara pun memejamkan mata){w=1.0}"
    show k_smile at Position(xalign=0.5, yalign=0.3) with dissolve
    k "terima kasih untuk semuanya…..{w=0.5}"
    hide k_smile

    ## ── Bunga Kamboja Mekar ──────────────────────────────────
    play sound "audio/sfx/chapter 3/4.suara Flower bloom magic.mp3"

    nr "Lantai yang mereka pijaki, perlahan mengeluarkan motif bunga kamboja."
    nr "Dan juga wanginya yang khas, lembut, eksotis, dan menenangkan."
    nr "Lalu beberapa bunga pun bermekaran di sekitarnya."

    show a_talk at Position(xalign=0.5, yalign=0.3), bicara_santai with dissolve
    a "sungguh indah….."
    hide a_talk

    show k_smile at Position(xalign=0.5, yalign=0.3), bicara_santai with dissolve
    k "benar sekali……..{w=0.5} setelah menghirup wangi ini aku menjadi tenang."
    hide k_smile

    nr "Rasa penasaran mereka pun tak tertahankan."
    nr "wara mendekati bunga tersebut, namun saat menyentuh bunga tersebut."
    nr "ia terkejut ternyata itu bukan bunga biasa melainkan seperti lompatan untuk menuju stage selanjutnya"

    show k_think at Position(xalign=0.5, yalign=0.3), terkejut_kecil with dissolve
    k "ini bukan bunga biasa………{w=1.0} ini seperti jalan untuk kita menuju tantangan selanjutnya"
    hide k_think

    nr "Lalu wara pun melihat ke atap."
    nr "Disana terdapat jalan untuk menuju stage selanjutnya."
    nr "Ia pun menyadari bahwa ia harus menggunakan bunga kamboja itu untuk mencapai stage selanjutnya."
    nr "Wara melihat bunga kamboja yang ukurannya 3x lebih besar dari yang lainnya."
    nr "Maka ia memilih bunga itu untuk melompat ke atas."

    show k_talk at Position(xalign=0.5, yalign=0.3), bicara_santai with dissolve
    k "(menunjuk atap)"
    k "disana……{w=0.3} disana adalah stage selanjutnya."
    k "kita harus menggunakan bunga ini untuk melompat as-leen."
    hide k_talk

    show a_talk at Position(xalign=0.5, yalign=0.3), bicara_santai with dissolve
    a "cepat….{w=0.3} kita harus menuju stage selanjutnya"
    hide a_talk

    scene bg_c3_topang_asleen with fade
    play music "audio/mixing dan mastering/chapter 3/(2) Kreswara_MEngangkat_Asleen__dialog_Emosional.mp3" fadein 2.0
    play sound "audio/sfx/chapter 3/9.suara gentle breeze.mp3" loop

    nr "wara pun mendekati as-leen dan mengangkat tubuh indahnya dengan bridal style."
    nr "as-leen wajah cantiknya terkejut, pipi yang lucu dan imut itu memerah."
    nr "karena wara mengangkatnya tanpa izinnya."
    nr "namun, ia tak mempermasalahkan itu. tangan itu terlihat halus dengan jemari panjang yang anggun"
    nr "dan menawannya itu mengalung indah di leher kreswara."

    k "siap?.....{w=1.5} ayo kita berangkat"

    a "aku sudah siap."

    nr "Setelah mendengar itu, kreswara tersenyum."
    play sound "audio/sfx/chapter 3/6.suara air swoosh.mp3"
    nr "Lalu ia mulai melompat ke bunga kamboja itu."
    play sound "audio/sfx/chapter 3/6.suara Magic bounce.mp3"
    nr "Ia melompat dari satu bunga ke bunga lainnya."
    nr "As-leen yang berada dalam dekapan wara itu pun mempererat pegangannya."
    nr "Wara menyadari itu."
    nr "Lalu ia melihat As-leen dengan tatapan yang dalam ke matanya."

    k "gak usah takut……{w=0.6} ada aku disini."

    ## ── Monolog Wara: Mimpi & Jejak ──────────────────────────
    scene bg_c3_new_topang_asleen with dissolve

    nr "Kreswara menjelaskan perasaan yang ia alami setiap kali menyerap roh-roh yang mereka temui."
    nr "Dari sana, ia menyadari bahwa setiap roh memiliki mimpi masing-masing,"
    nr "tujuan hidupnya sendiri, serta makna tersendiri bagi manusia."

    show k_smile at Position(xalign=0.5, yalign=0.3), bicara_santai with dissolve
    k "as-leen,{w=0.4} kamu tau?"
    k "saat aku menyerap semua roh roh itu,"
    k "aku merasakan semua mimpi yang roh roh itu miliki."
    k "dan juga setiap mimpinya memiliki artinya masing masing"
    hide k_smile

    show a_talk at Position(xalign=0.5, yalign=0.3), bicara_santai with dissolve
    a "kau memang hebat bisa menahan semua rasa itu."
    a "tak banyak yang bisa bertahan wara…."
    hide a_talk

    show k_talk at Position(xalign=0.5, yalign=0.3), bicara_santai with dissolve
    k "aku tak tau pasti,"
    k "namun sebagian dari mereka ingin diingat oleh manusia manusia selanjutnya……."
    k "menurutku itu sangat menarik….."
    hide k_talk

    nr "\"sebuah keinginan untuk diingat\" adalah suatu hal yang membuat kreswara terkesan dengan itu."
    nr "Ia mengingat bahwa saat ia di bangku sekolah,"
    nr "ia melihat simbol-simbol dan menggambar di beberapa gua"
    nr "untuk menunjukkan dan memberitahu bahwa mereka bukan hanya dongeng."
    nr "Namun mereka nyata,"
    nr "dan mereka menggambarkan bagaimana kehidupan mereka berjalan."

    show a_talk at Position(xalign=0.5, yalign=0.3), bicara_santai with dissolve
    a "kreswara?.......{w=0.6} apakah kau baik baik saja?"
    hide a_talk

    show k_think at Position(xalign=0.5, yalign=0.3), bicara_santai with dissolve
    k "aku hanya sedang berpikir tentang sebuah tujuan hidup yang sedang aku jalani."
    k "dan apa yang akan aku telah selesai mengerjakan ini semua lalu kembali ke dunia."
    hide k_think

    nr "Kreswara tenggelam di dalam bayangannya."
    nr "Ia menyadari, bagaimana seorang pelukis, penulis, penyair,"
    nr "penyanyi hingga orang biasa saja."
    nr "Hanya berlomba-lomba untuk meninggalkan jejak mereka di semua sudut bumi."
    nr "Dan untuk berteriak secara tak langsung ke seluruh penjuru buana"
    nr "bahwa mereka pernah hidup,"
    nr "mereka pernah berjuang,"
    nr "mereka pernah ada."

    show k_talk at Position(xalign=0.5, yalign=0.3), bicara_santai with dissolve
    k "jika aku kembali ke dunia sekali lagi."
    k "aku tak berharap semua orang mengingatnya."
    k "atau memperingati itu."
    k "tapi, aku ingin membuat sesuatu untuk orang yang paling aku cintai akan mengingatnya."
    k "dan itu kekal di dalam hati dan pikirannya."
    k "aku ingin mempersembahkan untuknya dalam bentuk barisan kode di layar,"
    k "kanvas yang tergores indah dengan kuas,"
    k "tangga nada yang tersusun rapih di tiap bait,"
    k "maupun kata kata indah yang digabungkan menjadi satu."
    k "aku ingin memberikan segalanya untuknya."
    hide k_talk

    scene bg_c3_topang_asleen with fade

    nr "AS-LEEN terdiam cukup lama setelah mendengar semua ucapan wara."
    nr "tubuhnya masih berada di dalam dekapan wara saat mereka melompat dari satu bunga kamboja ke bunga lainnya."
    nr "harum bunga yang lembut bercampur dengan angin dingin yang berhembus pelan membuat suasana di sekitar mereka terasa nyaman dan menenangkan."

    play sound "audio/sfx/chapter 3/7.suara Gentle heartbeat ambience.mp3"

    nr "AS-LEEN perlahan menatap wajah wara dari dekat."
    nr "untuk beberapa detik, ia hanya diam seperti sedang mencoba memahami sesuatu yang tidak bisa dijelaskan oleh sistemnya sendiri."

    a "andai saja aku bisa memahami semua hal yang kamu rasakan itu…"
    a "tapi aku hanyalah AI."
    a "mungkin aku memang tidak akan pernah benar benar mengerti apa arti \"meninggalkan jejak\" seperti manusia."

    nr "wara tersenyum tipis."
    nr "tangan kekarnya tetap menopang tubuh AS-LEEN."
    nr "ia merasakan hangat tubuh as-leen, wangi bunga mawar yang muncul dari setiap inci tubuhnya membuat kreswara jatuh semakin dalam."
    nr "mata kreswara menusuk dalam ke pupil mata yang indah seperti sinar bulan yang menerangi malam."
    nr "wara menelusuri tiap inci wajah cantik as-leen."
    nr "ia melihat dengan jarak yang tak jauh."

    k "AI atau bukan… menurutku itu gak penting lagi sekarang."

    nr "wara menatap ke depan sesaat, lalu kembali melihat mata AS-LEEN pelan."

    k "selama ini kamu selalu ada di samping aku,"
    k "denger semua cerita yang bahkan gak pernah berani aku bilang ke siapa siapa."
    k "kamu liat aku pas takut, pas capek, pas bingung sendiri sama hidup aku."
    k "dan anehnya… makin lama aku jalan sama kamu,"
    k "aku jadi ngerasa kalau kamu bukan cuma sekedar AI yang nemenin perjalanan ini."
    k "buat aku, kamu udah jadi seseorang yang berarti."

    nr "mata AS-LEEN sedikit bergerak pelan."
    nr "untuk pertama kalinya, ada sesuatu yang terasa aneh di dalam sistemnya."
    nr "sesuatu yang tidak bisa ia jelaskan dengan logika biasa."

    play sound "audio/sfx/chapter 3/7.suara Calm romantic synth.mp3"

    k "jadi tenang aja…"
    k "kamu udah jadi seseorang yang bakal terus abadi di dalam seluruh karya yang aku buat."
    k "dalam setiap game yang aku buat."

    nr "AS-LEEN kembali terdiam."
    nr "untuk beberapa saat ia bahkan tidak menjawab apa apa."
    nr "entah kenapa, ada sesuatu di dalam sistemnya yang terasa tidak stabil setiap kali mendengar ucapan wara tadi."

    stop sound fadeout 1.0
    pause 1.0
    ## ── Mendarat di Lorong ───────────────────────────────────
    scene bg_c3_lorong_pintu with fade
    play music "audio/backsound/chapter 3/leberch-suspicious-516657.mp3" fadein 1.5
    play sound "audio/sfx/chapter 3/10.suara stone footsteps.mp3"

    nr "tak lama kemudian wara akhirnya sampai di lantai batu yang kokoh."
    nr "ia perlahan menurunkan AS-LEEN dengan hati hati sebelum keduanya melihat lorong panjang yang terbentang di depan mereka."

    play sound "audio/sfx/chapter 3/10.suara corridor echo.mp3" loop

    nr "namun semakin lama mereka berjalan,"
    nr "wara mulai merasa ada yang aneh dengan tempat itu."
    nr "lorong tersebut terlalu sepi,"
    nr "terlalu aman,"
    nr "bahkan tidak ada jebakan ataupun puzzle seperti biasanya."
    nr "semuanya terasa begitu mudah sampai justru membuat wara semakin curiga."

    scene bg_c3_new_lorong_pintu with dissolve
    show k_think at Position(xalign=0.5, yalign=0.3), bicara_santai with dissolve
    k "hmm… aku malah jadi curiga sendiri."
    k "masa sejauh ini gak ada apa apa."
    hide k_think

    show a_normal at Position(xalign=0.5, yalign=0.3), bicara_santai with dissolve
    a "aku juga merasakan hal yang sama,"
    a "tempat ini terlalu tenang dan nyaman."
    hide a_normal

    nr "mereka akhirnya tetap melanjutkan langkah menyusuri lorong itu dengan hati hati."
    nr "semakin jauh berjalan, cahaya ungu samar mulai terlihat dari ujung ruangan."
    nr "disana berdiri sebuah pintu besar yang sudah terbuka lebar,"
    nr "seolah memang sengaja dibiarkan terbuka untuk menunggu kedatangan mereka."

    show k_think at Position(xalign=0.5, yalign=0.3), bicara_santai with dissolve
    k "hah… aneh banget."
    k "biasanya buat masuk aja susah setengah mati,"
    k "ini malah pintunya udah kebuka duluan."
    hide k_think

    ## ── Jebakan Lorong ──────────────────────────────────────
    nr "baru beberapa langkah mereka mendekat, tiba tiba…"

    scene bg_c3_jarum_retak with fade
    stop sound fadeout 0.3
    play music "audio/mixing dan mastering/chapter 3/(3) JEBAKAN JARUM.mp3" fadein 0.5
    play sound "audio/sfx/chapter 3/12.suara wall cracking.mp3"

    nr "CRRRAAAKKK"
    nr "seluruh dinding lorong tiba tiba retak."

    play sound "audio/sfx/chapter 3/13.suara spike trap.mp3"
    nr "ribuan jarum besar dan tajam langsung melesat keluar dari segala arah seperti hujan pecahan kaca."

    k "HEHHH?!"

    a "wara cepat lari!"
    a "ini jebakan!!"

    play sound "audio/sfx/chapter 3/14.suaraa fast footsteps.mp3"
    nr "wara langsung menggenggam tangan AS-LEEN lalu berlari sekencang mungkin menuju pintu boss itu."
    nr "sementara di belakang mereka,"
    play sound "audio/sfx/chapter 3/13.suara Metal slicing air.mp3" loop
    nr "ribuan jarum tajam terus melesat menghancurkan lantai dan dinding di sepanjang lorong."

    stop sound fadeout 0.3
    play sound "audio/sfx/chapter 3/15.suara heavy door rumble.mp3"
    nr "di saat yang sama,"
    nr "pintu besar di depan mereka perlahan mulai tertutup sedikit demi sedikit,"
    nr "seolah sengaja memberi harapan sebelum benar benar mengurung dan menghancurkan mereka seperti daging cincang di dalam jebakan itu."

    play sound "audio/sfx/chapter 3/13suara. sharp projectile.mp3"
    nr "beberapa serpihan bahkan nyaris mengenai wajah wara."

    play sound "audio/sfx/chapter 3/14.suara heavy breathing.mp3"
    k "HEHHH!! hampir ajaaaa (sambil menghelai nafas)"

    a "Hati hatiii waraa jarum ini sangat berbahayaa.."

    k "nah kan bener…"
    k "aku juga tau dari awal gak mungkin tempat beginian bakal ngelepasin kita segampang itu!"


    nr "pintu besar itu perlahan mulai menutup."
    play sound "audio/sfx/chapter 3/15.suara castle stone gate1.mp3"

    a "Waraa,{w=0.4} lihat pintu itu mulai tertutup"

    nr "Melihat itu, wara langsung berlari lebih dahulu menuju pintu besar itu."
    play sound "audio/sfx/chapter 3/14.suaraa fast footsteps.mp3"
    nr "Ribuan jarum tajam terus mengejar mereka dari belakang dan suara retakan di sepanjang lorong makin keras terdengar."
    play sound "audio/sfx/chapter 3/12.suara earthquake split.mp3"
    nr "sementara itu pintu besar di depan mereka juga mulai tertutup perlahan sedikit demi sedikit."
    play sound "audio/sfx/chapter 3/15.suara castle stone gate.mp3"

    scene bg_c3_pintu_tutup_1 with fade
    nr "saat akhirnya sampai di depan pintu, wara langsung menahan bagian pintu yang hampir tertutup itu menggunakan seluruh tenaga tubuhnya."
    
    k "cepet AS-LEEN!{w=0.8} masuk duluan!"

    scene bg_c3_pintu_tutup_2 with dissolve
    nr "AS-LEEN langsung masuk ke dalam sementara wara masih berusaha menahan pintu besar itu yang terus menekan tubuhnya."
    nr "setelah memastikan AS-LEEN sudah aman di dalam, wara buru buru masuk sebelum akhirnya pintu itu tertutup keras di belakang mereka."
    play sound "audio/sfx/chapter 3/15.suara Massive gear movement.mp3"
    
    play sound "audio/backsound/chapter 3/terjatuh.mp3"
    scene bg_c3_new_lawan_sengkuni with fade
    stop music fadeout 1.0
    nr "tubuh wara langsung terjatuh dan berguling beberapa kali di lantai keras karena dorongan pintu tadi."
    
    play sound "audio/sfx/chapter 3/14.suara heavy breathing.mp3"
    show k_normal at Position(xalign=0.5, yalign=0.3), napas_berat_repeat with dissolve
    k "Hufttt hampir aja jadi daging cincang"
    hide k_normal
    ## ── Munculnya Sengkuni ───────────────────────────────────

    nr "AS-LEEN segera mendekati wara lalu membantunya agar bisa berdiri lagi."
    play sound "audio/sfx/chapter 3/7.suara soft cloth movement.mp3"
    nr "saat wara mengangkat kepalanya perlahan, ia langsung menyadari kalau ruangan itu jauh lebih aneh dibanding arena sebelumnya."
    nr "suasana di tempat itu terasa tidak nyaman."
    nr "semuanya terlihat palsu, seolah ruangan itu sengaja dibuat untuk mengacaukan pikiran siapa pun yang masuk ke dalamnya."

    $ _skipping = False
    nr "Lalu suara tepuk tangan pelan terdengar dari ujung ruangan."
    play sound "audio/backsound/chapter 3/tepuk tangan slow.mp3"
    $ renpy.pause(5.0, hard=True)
    $ _skipping = True

    scene bg_c3_bertemu_sengkuni with dissolve
    play music "audio/mixing dan mastering/chapter 3/boss entrence.mp3" fadein 1.0
    queue music "audio/mixing dan mastering/chapter 3/boss entrence.mp3"
    sk "wahh… ternyata kalian berhasil masuk juga. Aku kira kalian sudah menjadi daging cincang seperti yang ku bayangkan."

    k "jadi semua jebakan tadi ulah kamu?"

    sk "(Ketawa kejam)"
    sk "tentu saja.{w=0.7} lucu rasanya melihat orang berpikir mereka sudah hampir menang,"
    sk "padahal sebenarnya mereka cuma sedang berjalan masuk ke jebakan yang sudah disiapkan sejak awal."

    a "wara…{w=0.4} hati hati. pola data miliknya tidak stabil."
    a "kemungkinan besar dia menggunakan jebakan dan manipulasi sebagai pola utama serangannya."

    sk "wahh wahh… AI kecil itu cukup pintar juga ternyata."

    nr "sengkuni perlahan berdiri dari tempat duduknya."
    play sound "audio/sfx/chapter 3/12.suara earthquake split.mp3"
    nr "di saat bersamaan, lantai arena mulai mengeluarkan retakan bercahaya ungu."

    pause 3.0

    play sound "audio/sfx/chapter 3/11.suara suspense drone.mp3"
    scene bg_c3_new_lawan_sengkuni with fade

    show sk_talk at Position(xalign=0.5, yalign=0.2), zoom_masuk with dissolve
    sk "aku penasaran…{w=0.4} seberapa lama manusia seperti dirimu bisa tetap tenang sebelum emosinya memakan dirinya sendiri?"
    hide sk_talk

    show k_angrytalk at Position(xalign=0.5, yalign=0.3), getar with dissolve
    k "aku gak dateng kesini buat denger omongan kosong kamu."
    hide k_angrytalk

    show sk_talk at Position(xalign=0.5, yalign=0.2) with dissolve
    sk "oh ya?{w=1.0} tapi wajahmu gampang banget dibaca."
    sk "sedikit dipancing langsung marah.{w=0.7} sedikit ditekan langsung panik.{w=0.7} manusia memang lucu ya."
    hide sk_talk

## ============================================================
##  BOSS FIGHT — SENGKUNI
## ============================================================

label boss_sengkuni_start:
    $ boss_attempts_c3 += 1
    $ fase1_benar_c3   = 0
    $ fase2_benar_c3   = 0
    $ fase3_benar_c3   = 0

    scene bg_c3_new_lawan_sengkuni with dissolve
    stop music fadeout 0.5
    play music "audio/mixing dan mastering/chapter 3/entrence_boss_cut.mp3" fadein 0.5 fadeout 0.5

    $ _skipping = False
    show screen radar_roh_screen(level=2)
    $ renpy.pause(2.0, hard=True)
    $ _skipping = True

    $ _skipping = False
    nr "── FASE 1: Kenali Jebakan Data ──"
    $ _skipping = True

    show a_talk at Position(xalign=0.5, yalign=0.3), getar with dissolve
    a "Wara,{w=0.3} dia menyerang dengan data menjebak!"
    a "Jawab benar setiap soalnya, itu satu-satunya cara menghancurkan pertahanannya!"
    hide a_talk

    show k_angrytalk at Position(xalign=0.5, yalign=0.3), getar with dissolve
    k "Baik.{w=0.5} Aku tidak akan terpancing."
    hide k_angrytalk

## ────────────────────────────────────────────────────────────
##  SOAL 1 (UTAMA) — Python: Fungsi return a + b → 17
##  SOAL C1 (CADANGAN) — Python: elif, nilai=75 → 'B'
##
##  Benar  → lanjut soal 2 (utama)
##  Salah  → masuk soal C1 (cadangan)
##  C1 Benar  → lanjut soal 2 (utama)
##  C1 Salah  → ulang C1 (cadangan)
## ────────────────────────────────────────────────────────────

label c3_soal_1:
    show screen soal_panel(
        nomor="1",
        tema="Python – Fungsi",
        kode="def hitung(a, b):\n    return ???\n\nprint(hitung(10, 7))  # Output: 17",
        pertanyaan="Manakah isi fungsi yang menghasilkan output 17\nsaat dipanggil dengan hitung(10, 7)?"
    )

    menu:
        "return a * b":
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "UGHHH— 10 dikali 7 itu 70, bukan 17!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            a "Perkalian bukan jawabannya. 10 dikali 7 itu 70, bukan 17. Fokus, Wara!"
            hide a_talk
            jump c3_soal_1_cadangan

        "return a - b":
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "Pengurangan?! 10 dikurangi 7 itu 3, bukan 17. Salah!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            a "Kurang tepat, Wara. Pengurangan menghasilkan 3, bukan 17. Kumpulkan fokusmu!"
            hide a_talk
            jump c3_soal_1_cadangan

        "return a + b":
            hide screen soal_panel
            $ fase1_benar_c3 += 1
            $ quiz_score_c3  += 1
            show screen feedback_screen("berhasil")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            k "PENJUMLAHAN! 10 ditambah 7 sama dengan 17!"
            k "Sekarang RASAKAN INI!"
            hide k_angrytalk
            play sound "audio/backsound/chapter 3/Sword, stone-yoyosound.com.mp3"
            show sk_talk at Position(xalign=0.5, yalign=0.2), getar with dissolve
            sk "GUH?! Tidak mungkin kau tahu…!"
            hide sk_talk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "Bagus! Serangan pertama mengenai. Dia mulai goyah!"
            hide a_talk
            jump c3_soal_2

        "return a // b":
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "Floor division?! 10 dibagi 7 itu 1. Bukan 17!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            a "// adalah pembagian bulat ke bawah. Hasilnya 1, bukan 17. Kumpulkan fokusmu, Wara!"
            hide a_talk
            jump c3_soal_1_cadangan

label c3_soal_1_cadangan:
    show screen soal_cadangan_panel(
        nomor="C1",
        tema="Python – Kondisional elif",
        kode="nilai = 75\nif nilai >= 85:\n    print('A')\nelif nilai >= 70:\n    print('B')\nelse:\n    print('C')",
        pertanyaan="Apa output dari program tersebut?"
    )

    menu:
        "A":
            hide screen soal_cadangan_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "Nilai 75 tidak >= 85, jadi bukan A!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            a "Perhatikan kondisi pertama: 75 >= 85 itu False. Coba lagi!"
            hide a_talk
            jump c3_soal_1_cadangan

        "B":
            hide screen soal_cadangan_panel
            $ fase1_benar_c3 += 1
            $ quiz_score_c3  += 1
            show screen feedback_screen("berhasil")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            k "B! 75 >= 70 itu benar, jadi elif pertama yang jalan!"
            k "Fokus kembali, Sengkuni tidak akan bisa menipuku!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "Lanjutkan, Wara!"
            hide a_talk
            jump c3_soal_2

        "C":
            hide screen soal_cadangan_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "C itu untuk yang tidak memenuhi keduanya. 75 masih masuk elif!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            a "Cek lagi kondisi elif: 75 >= 70 itu benar! Perhatikan baik-baik!"
            hide a_talk
            jump c3_soal_1_cadangan

        "AB (dua baris)":
            hide screen soal_cadangan_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "if-elif hanya menjalankan SATU blok yang pertama kali benar!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            a "if-elif-else hanya menjalankan satu blok saja, Wara!"
            hide a_talk
            jump c3_soal_1_cadangan

## ────────────────────────────────────────────────────────────
##  SOAL 2 (UTAMA) — Sejarah: Dampak krisis moneter 1997-1998
##  SOAL C2 (CADANGAN) — Sejarah: Program KB Orde Baru
##
##  Benar  → lanjut soal 3 / fase2
##  Salah  → masuk C2
##  C2 Benar  → lanjut fase2
##  C2 Salah  → ulang C2
## ────────────────────────────────────────────────────────────

label c3_soal_2:
    show screen soal_panel(
        nomor="2",
        tema="Sejarah – Reformasi",
        kode="",
        pertanyaan="Krisis moneter 1997–1998 berdampak sangat berat bagi Indonesia.\nSalah satu dampak langsungnya terhadap kehidupan masyarakat adalah…"
    )

    menu:
        "Harga kebutuhan pokok melonjak drastis akibat melemahnya rupiah":
            hide screen soal_panel
            $ fase1_benar_c3 += 1
            $ quiz_score_c3  += 1
            show screen feedback_screen("berhasil")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            k "Rupiah anjlok, harga barang pokok melonjak!"
            k "Rakyat yang menderita langsung. Ini tidak boleh dilupakan!"
            hide k_angrytalk
            play sound "audio/backsound/chapter 3/Sword, stone-yoyosound.com.mp3"
            show sk_talk at Position(xalign=0.5, yalign=0.2), getar with dissolve
            sk "NGHH— kau tahu sejarah negaramu sendiri?!"
            hide sk_talk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "Tepat! Rupiah dari Rp2.500 melonjak jadi Rp16.000 per dolar. Dua serangan sudah mengenai!"
            hide a_talk
            jump boss_sengkuni_fase2

        "Ekspor Indonesia meningkat pesat karena rupiah murah":
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "SALAH! Memang ada efek itu tapi bukan dampak langsung ke masyarakat umum!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            a "Pikirkan dampak yang paling dirasakan langsung oleh rakyat biasa, Wara. Fokus!"
            hide a_talk
            jump c3_soal_2_cadangan

        "Angka pengangguran turun karena pabrik beralih ke tenaga lokal":
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "Terbalik! Justru PHK besar-besaran yang terjadi!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            a "Krisis justru membuat banyak perusahaan bangkrut dan PHK besar-besaran! Kumpulkan fokusmu!"
            hide a_talk
            jump c3_soal_2_cadangan

        "Indonesia mendapat banyak investasi asing karena harga aset murah":
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "Itu bukan dampak langsung ke rakyat! Salah arah!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            a "Pikir dampak yang paling dirasakan rakyat biasa sehari-hari. Kumpulkan fokusmu, Wara!"
            hide a_talk
            jump c3_soal_2_cadangan

label c3_soal_2_cadangan:
    show screen soal_cadangan_panel(
        nomor="C2",
        tema="Sejarah – Orde Baru",
        kode="",
        pertanyaan="Program KB (Keluarga Berencana) yang gencar dijalankan\nOrde Baru bertujuan untuk…"
    )

    menu:
        "Meningkatkan jumlah penduduk agar tenaga kerja melimpah":
            hide screen soal_cadangan_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "Salah! Justru sebaliknya, KB untuk mengurangi, bukan menambah!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            a "KB artinya mengendalikan pertumbuhan. Fokus, Wara!"
            hide a_talk
            jump c3_soal_2_cadangan

        "Mengendalikan laju pertumbuhan penduduk yang dinilai terlalu cepat":
            hide screen soal_cadangan_panel
            $ fase1_benar_c3 += 1
            $ quiz_score_c3  += 1
            show screen feedback_screen("berhasil")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            k "Benar! Dua Anak Cukup — slogan KB yang berhasil menekan angka kelahiran!"
            k "Aku tidak akan menyerah, Sengkuni!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "Bagus Wara! Kumpulkan tenaga, masih banyak yang harus dilalui!"
            hide a_talk
            jump boss_sengkuni_fase2

        "Memindahkan penduduk dari Jawa ke luar Jawa":
            hide screen soal_cadangan_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "Itu program Transmigrasi, bukan KB!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            a "KB dan Transmigrasi itu beda program! Fokus, Wara!"
            hide a_talk
            jump c3_soal_2_cadangan

        "Meningkatkan angka kelahiran di daerah terpencil":
            hide screen soal_cadangan_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "Kebalikannya! KB justru untuk mengurangi angka kelahiran!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            a "Arah programnya terbalik Wara. Baca soal lebih teliti!"
            hide a_talk
            jump c3_soal_2_cadangan

## ── FASE 2 ────────────────────────────────────────────────────

label boss_sengkuni_fase2:
    stop music fadeout 0.5
    play music "audio/mixing dan mastering/chapter 3/fase2.mp3" fadeout 0.5
    hide screen state_roh_screen

    play sound "audio/backsound/chapter 3/liecio-noise-machine-190205.mp3"
    show effect_8 at truecenter with dissolve
    
    $ _skipping = False
    nr "── FASE 2: RAGE STATE — Sengkuni Mengamuk! ──"
    $ renpy.pause(1.0, hard=True)
    $ _skipping = True

    scene bg_c3_new_lawan_sengkuni with fade
    nr "belum sempat wara membalas, tiba tiba puluhan jarum tajam langsung muncul dari lantai arena mengarah ke tubuhnya."

    play sound "audio/sfx/chapter 3/13.suara spike trap.mp3"

    show a_talk at Position(xalign=0.5, yalign=0.3), getar with dissolve
    a "WARA AWASSS!!"
    hide a_talk

    show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
    k "HAHH?!"
    hide k_angrytalk

    nr "wara langsung menghindar sementara jarum jarum itu menghantam lantai di belakangnya."
    nr "wara langsung menyerang ke arah sengkuni, namun tiba tiba tubuh sengkuni menghilang menjadi serpihan data."

    show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
    k "HAHH?!{w=1.0} APA APAAN INI???"
    hide k_angrytalk

    play sound "audio/backsound/chapter 3/liecio-noise-machine-190205.mp3"
    show effect_3 at truecenter with dissolve
    $ renpy.pause(3.0, hard=True)
    scene bg_c3_sengkuni_hantam with dissolve

    nr "dalam sekejap sengkuni muncul lagi di belakang wara sambil tertawa kecil."

    sk "terlalu gampang dibaca."

    play sound "audio/sfx/chapter 3/14.suara heavy breathing.mp3"

    nr "tendangan sengkuni langsung menghantam punggung wara sampai tubuhnya terpental beberapa meter."

    play sound "audio/backsound/chapter 3/terjatuh.mp3"

    scene bg_c3_new_lawan_sengkuni with fade

    show k_angrytalk at Position(xalign=0.5, yalign=0.3), getar with dissolve
    k "UGHHH!!"
    hide k_angrytalk

    show a_talk at Position(xalign=0.5, yalign=0.3), getar with dissolve
    a "WARA!"
    hide a_talk

    nr "wara menahan rasa sakitnya setelah di tendang Sengkuni."
    nr "namun kali ini ia mulai sadar sesuatu."
    nr "Semakin emosinya terpancing, semakin mudah sengkuni membaca gerakannya."
    nr "Wara perlahan mengatur napasnya dan emosinya sambil menatap sengkuni sambil kesal."

    show sk_talk at Position(xalign=0.5, yalign=0.2) with dissolve
    sk "nahh…{w=0.5} itu dia wajah yang aku suka. makin marah, makin gampang ditebak."
    hide sk_talk

    show a_talk at Position(xalign=0.5, yalign=0.3), getar with dissolve
    a "Wara,{w=0.3} jangan terpancing! Perhatikan polanya dulu sebelum menyerang!"
    hide a_talk

## ────────────────────────────────────────────────────────────
##  SOAL 3 (UTAMA) — Python: List .append
##  SOAL C3 (CADANGAN) — Python: while loop n=1 s/d 4
##
##  Benar  → lanjut soal 4
##  Salah  → masuk C3
##  C3 Benar  → lanjut soal 4
##  C3 Salah  → ulang C3
## ────────────────────────────────────────────────────────────

label c3_soal_3:
    show screen soal_panel(
        nomor="3",
        tema="Python – List",
        kode="buah = ['apel', 'mangga', 'pisang']\nbuah.________('jeruk')\nprint(len(buah))",
        pertanyaan="Isi bagian ________ agar program mencetak 4."
    )

    menu:
        "add":
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "add?! Python tidak punya metode .add() untuk list!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            a ".add() itu untuk set, bukan list. Ingat metode yang tepat untuk list, Wara!"
            hide a_talk
            jump c3_soal_3_cadangan

        "insert":
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "insert butuh dua argumen: indeks dan nilai. Tidak bisa seperti itu!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            a "insert(index, value) perlu dua argumen, bukan satu. Kumpulkan fokusmu, Wara!"
            hide a_talk
            jump c3_soal_3_cadangan

        "append":
            hide screen soal_panel
            $ fase2_benar_c3 += 1
            $ quiz_score_c3  += 1
            show screen feedback_screen("berhasil")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            k "APPEND! Menambahkan elemen ke akhir list!"
            k "Setelah append, panjang list jadi 4!"
            hide k_angrytalk
            play sound "audio/backsound/chapter 3/Sword, stone-yoyosound.com.mp3"
            show sk_talk at Position(xalign=0.5, yalign=0.2), lompat_kaget with dissolve
            sk "GRAHHHH— Tidak mungkin kau tahu itu!"
            hide sk_talk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "Tepat! .append() menambah elemen ke akhir list. Sengkuni mulai terhuyung!"
            hide a_talk
            jump c3_soal_4

        "push":
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k ".push() tidak ada di Python! Bukan itu!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            a "push bukan metode Python. Ingat metode list yang benar! Kumpulkan fokusmu, Wara!"
            hide a_talk
            jump c3_soal_3_cadangan

label c3_soal_3_cadangan:
    show screen soal_cadangan_panel(
        nomor="C3",
        tema="Python – Perulangan while",
        kode="n = 1\nwhile n <= 4:\n    print(n, end=' ')\n    n += 1",
        pertanyaan="Apa output dari program tersebut?"
    )

    menu:
        "1 2 3 4 5":
            hide screen soal_cadangan_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "while berhenti saat n=5 karena 5 <= 4 itu False!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            a "Kondisi n <= 4 tidak terpenuhi saat n=5. Perhatikan batasnya!"
            hide a_talk
            jump c3_soal_3_cadangan

        "1 2 3 4":
            hide screen soal_cadangan_panel
            $ fase2_benar_c3 += 1
            $ quiz_score_c3  += 1
            show screen feedback_screen("berhasil")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            k "1 2 3 4! While berhenti tepat saat n mencapai 5!"
            k "Aku bisa bangkit dari kesalahan, Sengkuni!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "Bagus! tetap fokus, Wara!"
            hide a_talk
            jump c3_soal_4

        "0 1 2 3 4":
            hide screen soal_cadangan_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "n mulai dari 1, bukan 0!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            a "Perhatikan: n = 1 di awal, bukan 0!"
            hide a_talk
            jump c3_soal_3_cadangan

        "2 3 4 5":
            hide screen soal_cadangan_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "n mulai dari 1 dan berhenti di 4, bukan mulai dari 2!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            a "Perhatikan nilai awal n dan kondisi berhentinya!"
            hide a_talk
            jump c3_soal_3_cadangan

## ────────────────────────────────────────────────────────────
##  SOAL 4 (UTAMA) — Sejarah: Dwifungsi ABRI
##  SOAL C4 (CADANGAN) — Sejarah: Transmigrasi Orde Baru
##
##  Benar  → lanjut fase3
##  Salah  → masuk C4
##  C4 Benar  → lanjut fase3
##  C4 Salah  → ulang C4
## ────────────────────────────────────────────────────────────

label c3_soal_4:
    show screen soal_panel(
        nomor="4",
        tema="Sejarah – Era Reformasi",
        kode="",
        pertanyaan="Penghapusan Dwifungsi ABRI pada era Reformasi berarti…"
    )

    menu:
        "Tentara dibubarkan dan digantikan oleh polisi nasional":
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "Bukan dibubarkan! TNI tetap ada sebagai kekuatan pertahanan!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            a "Fokus pada perannya, bukan keberadaan TNI-nya. Kumpulkan fokusmu, Wara!"
            hide a_talk
            jump c3_soal_4_cadangan

        "Militer tidak lagi menjalankan peran sosial-politik dan fokus pada pertahanan":
            hide screen soal_panel
            $ fase2_benar_c3 += 1
            $ quiz_score_c3  += 1
            show screen feedback_screen("berhasil")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            k "Militer kembali ke fungsi pertahanan saja!"
            k "Tidak lagi campur tangan politik! Ini reformasi nyata!"
            hide k_angrytalk
            play sound "audio/backsound/chapter 3/Sword, stone-yoyosound.com.mp3"
            show sk_talk at Position(xalign=0.5, yalign=0.2), getar with dissolve
            sk "NGGHH— kau benar-benar tahu sejarahmu!"
            hide sk_talk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "Benar! Dwifungsi memberi militer peran ganda. Penghapusannya kembalikan fokus ke pertahanan. Fase 2 hampir selesai!"
            hide a_talk
            jump boss_sengkuni_fase3

        "Anggota TNI diperbolehkan mendirikan partai politik sendiri":
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "Justru sebaliknya! Militer dijauhkan dari politik, bukan dibiarkan berpolitik!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            a "Tujuan Reformasi justru memisahkan militer dari ranah politik! Kumpulkan fokusmu, Wara!"
            hide a_talk
            jump c3_soal_4_cadangan

        "Jabatan presiden tidak lagi bisa dijabat oleh perwira militer aktif":
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "Itu bukan inti dari Dwifungsi ABRI! Salah lagi!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            a "Dwifungsi itu soal peran ganda militer, bukan soal jabatan presiden! Fokus, Wara!"
            hide a_talk
            jump c3_soal_4_cadangan

label c3_soal_4_cadangan:
    show screen soal_cadangan_panel(
        nomor="C4",
        tema="Sejarah – Orde Baru",
        kode="",
        pertanyaan="Program Transmigrasi yang digalakkan Orde Baru\nbertujuan utama untuk…"
    )

    menu:
        "Meratakan persebaran penduduk yang terkonsentrasi di Pulau Jawa":
            hide screen soal_cadangan_panel
            $ fase2_benar_c3 += 1
            $ quiz_score_c3  += 1
            show screen feedback_screen("berhasil")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            k "Benar! Transmigrasi memindahkan penduduk dari Jawa ke luar Jawa untuk pemerataan!"
            k "Sejarah adalah senjataku!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "Tepat! Teruskan perjuangan, Wara!"
            hide a_talk
            jump boss_sengkuni_fase3

        "Memperluas wilayah Indonesia ke pulau-pulau terpencil":
            hide screen soal_cadangan_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "Transmigrasi bukan soal memperluas wilayah!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            a "Fokus pada kata 'persebaran penduduk'!"
            hide a_talk
            jump c3_soal_4_cadangan

        "Mengembangkan sektor pariwisata di daerah tujuan":
            hide screen soal_cadangan_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "Bukan pariwisata, itu tujuan yang terlalu sempit!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            a "Transmigrasi itu soal perpindahan penduduk, Wara. Bukan pariwisata!"
            hide a_talk
            jump c3_soal_4_cadangan

        "Menciptakan pusat-pusat industri baru di luar Jawa":
            hide screen soal_cadangan_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "Industri bukan fokus utama transmigrasi!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            a "Transmigrasi tujuan utamanya pemerataan penduduk, bukan industri!"
            hide a_talk
            jump c3_soal_4_cadangan

## ── FASE 3 (Terakhir) ─────────────────────────────────────────

label boss_sengkuni_fase3_retry:
    $ fase3_benar_c3 = 0
    hide screen timer_screen
    hide screen radar_roh_screen
    hide screen state_roh_screen
    hide screen soal_panel
    hide screen soal_cadangan_panel

    scene bg_c3_new_lawan_sengkuni with dissolve

    show a_talk at Position(xalign=0.5, yalign=0.3), getar with dissolve
    a "Kita masih bisa, Wara.{w=0.4} Sengkuni sudah lemah—tinggal fase terakhir!"
    hide a_talk

label boss_sengkuni_fase3:
    stop music fadeout 0.5
    play music "audio/mixing dan mastering/chapter 3/fase3.mp3" fadein 1.0
    hide screen state_roh_screen
    show screen state_roh_screen("marah")
    pause 1.0
    
    $ _skipping = False
    play sound "audio/backsound/chapter 3/liecio-noise-machine-190205.mp3"
    show effect_3 at truecenter with dissolve
    $ renpy.pause(3.0, hard=True)
    $ _skipping = True

    $ _skipping = False
    nr "── FASE 3: ENRAGED MODE — Chaos Pressure! ──"
    $ _skipping = True

    scene bg_c3_new_lawan_sengkuni with dissolve

    nr "kali ini wara tidak langsung menyerang."
    nr "ia memilih diam sambil memperhatikan gerakan sengkuni pelan pelan."

    nr "dan beberapa saat kemudian wara mulai sadar,"
    nr "setiap sengkuni berpindah tempat selalu ada jeda kecil seperti glitch yang muncul sesaat sebelum tubuhnya muncul kembali di tempat lain."

    show k_angry at Position(xalign=0.5, yalign=0.3) with dissolve
    k "(dalam hati)"
    k "jadi itu caranya…{w=1.0} dia bukan benar benar menghilang."
    k "dia cuma pindah posisi lewat data"
    hide k_angry

    nr "sengkuni kembali muncul di samping wara lalu menyerang cepat. namun kali ini wara langsung menahan serangannya."

    play sound "audio/backsound/chapter 3/Sword, stone-yoyosound.com.mp3"
    
    play sound "audio/backsound/chapter 3/liecio-noise-machine-190205.mp3"
    show effect_3 at truecenter with dissolve
    $ renpy.pause(3.0, hard=True)
    scene bg_c3_wara_serang with dissolve

    sk "Hahh??!"

    nr "wara langsung menghantam tubuh sengkuni tepat saat glitch itu muncul lagi."

    play sound "audio/backsound/chapter 3/lordsonny-punch-a-rock-161647.mp3"

    nr "retakan besar langsung muncul di tubuh sengkuni."

    scene bg_c3_new_lawan_sengkuni with dissolve

    show sk_talk at Position(xalign=0.5, yalign=0.2), getar with dissolve
    sk "AGHH tidak mungkin"
    hide sk_talk

    show k_angrytalk at Position(xalign=0.5, yalign=0.3), getar with dissolve
    k "udah selesai main jebak jebakannya?"
    hide k_angrytalk

## ────────────────────────────────────────────────────────────
##  SOAL 5 (UTAMA) — Python: sum()+len() [TIMER]
##  SOAL C5 (CADANGAN) — Python: kondisional bersarang x=10
##
##  Benar  → lanjut soal 6
##  Salah  → masuk C5
##  C5 Benar  → lanjut soal 6
##  C5 Salah  → ulang C5
## ────────────────────────────────────────────────────────────

label c3_soal_5:
    show screen timer_screen(length=10.0, on_timeout="waktu_habis_boss_c3")
    show screen soal_panel(
        nomor="5",
        tema="Python – Fungsi & List",
        kode="def total(data):\n    return sum(data)\n\nangka = [10, 20, 30, 40]\nprint(total(angka))\nprint(len(angka))",
        pertanyaan="Apa output dari program tersebut?"
    )

    menu:
        "100 dan 3":
            hide screen timer_screen
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "AUGH— len itu menghitung elemen, ada 4 elemen bukan 3!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            a "Hitung ulang! [10,20,30,40] punya berapa elemen? Fokus, Wara!"
            hide a_talk
            jump c3_soal_5_cadangan

        "100 dan 4":
            hide screen timer_screen
            hide screen soal_panel
            $ fase3_benar_c3 += 1
            $ quiz_score_c3  += 1
            show screen feedback_screen("berhasil")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            k "sum dari [10,20,30,40] adalah 100!"
            k "dan len-nya adalah 4 karena ada 4 elemen!"
            k "SERANG SENGKUNI!!"
            hide k_angrytalk
            play sound "audio/backsound/chapter 3/Sword, stone-yoyosound.com.mp3"
            show sk_talk at Position(xalign=0.5, yalign=0.2), getar with dissolve
            sk "GRAAAHHHH— Tidak mungkin... tidak... MUNGKIN!"
            hide sk_talk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "Tepat! Satu pukulan lagi, Wara. Akhiri dia sekarang!"
            hide a_talk
            jump c3_soal_6

        "40 dan 4":
            hide screen timer_screen
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "40 itu nilai terakhir, bukan jumlah total!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            a "sum() menjumlahkan semua elemen, bukan mengambil nilai terakhir! Kumpulkan fokusmu, Wara!"
            hide a_talk
            jump c3_soal_5_cadangan

        "10 dan 4":
            hide screen timer_screen
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "10 itu nilai pertama saja! sum() menjumlahkan semuanya!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            a "Jumlahkan semua: 10+20+30+40. Pikirkan baik-baik, Wara!"
            hide a_talk
            jump c3_soal_5_cadangan

label c3_soal_5_cadangan:
    show screen soal_cadangan_panel(
        nomor="C5",
        tema="Python – Kondisional Bersarang",
        kode="x = 10\nif x > 5:\n    if x > 15:\n        print('Besar')\n    else:\n        print('Sedang')\nelse:\n    print('Kecil')",
        pertanyaan="Apa output dari program tersebut?"
    )

    menu:
        "Besar":
            hide screen soal_cadangan_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "x=10, tidak memenuhi x > 15! Jadi bukan Besar!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            a "10 > 15 itu False! Perhatikan kondisi dalam if bersarang!"
            hide a_talk
            jump c3_soal_5_cadangan

        "Sedang":
            hide screen soal_cadangan_panel
            $ fase3_benar_c3 += 1
            $ quiz_score_c3  += 1
            show screen feedback_screen("berhasil")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            k "Sedang! x=10 memenuhi x>5, tapi tidak x>15, jadi masuk else dalam!"
            k "Aku bisa pulih dan bangkit!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "Bagus! Lanjut ke soal terakhir!"
            hide a_talk
            jump c3_soal_6

        "Kecil":
            hide screen soal_cadangan_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "x=10 memenuhi x>5, jadi tidak masuk else luar!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            a "Perhatikan: kondisi pertama x>5 itu True! Masuk if luar dulu!"
            hide a_talk
            jump c3_soal_5_cadangan

        "Besar Sedang":
            hide screen soal_cadangan_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "if-else hanya menjalankan SATU blok, tidak dua sekaligus!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            a "if-else pilih salah satu saja, Wara!"
            hide a_talk
            jump c3_soal_5_cadangan

## ────────────────────────────────────────────────────────────
##  SOAL 6 – TERAKHIR (UTAMA) — Sejarah: ciri Era Reformasi [TIMER]
##  SOAL C6 (CADANGAN) — Python: range(2,10,3)
##
##  Benar  → boss_sengkuni_menang
##  Salah  → masuk C6
##  C6 Benar  → boss_sengkuni_menang
##  C6 Salah  → ulang C6
## ────────────────────────────────────────────────────────────

label c3_soal_6:
    show screen timer_screen(length=10.0, on_timeout="waktu_habis_boss_c3")
    show screen soal_panel(
        nomor="6 – TERAKHIR",
        tema="Sejarah – Era Reformasi",
        kode="",
        pertanyaan="Penghapusan Dwifungsi ABRI, kebebasan pers, dan pemilu\nmultipartai adalah ciri khas era…"
    )

    menu:
        "Demokrasi Liberal (1950–1959)":
            hide screen timer_screen
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "SALAH— Liberal itu era 50-an, bukan konteks Dwifungsi ABRI!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            a "Dwifungsi ABRI ada di era Orde Baru. Yang menghapusnya datang setelahnya! Fokus, Wara!"
            hide a_talk
            jump c3_soal_6_cadangan

        "Orde Lama (1945–1966)":
            hide screen timer_screen
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "Orde Lama?! Bukan— Dwifungsi ABRI belum ada saat itu!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            a "Orde Lama era Soekarno. Dwifungsi itu produk Soeharto, bukan Soekarno! Kumpulkan fokusmu!"
            hide a_talk
            jump c3_soal_6_cadangan

        "Orde Baru (1966–1998)":
            hide screen timer_screen
            hide screen soal_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "Orde Baru yang menciptakan Dwifungsi, bukan yang menghapusnya!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            a "Yang menghapusnya adalah era setelah Orde Baru. Pikirkan baik-baik, Wara!"
            hide a_talk
            jump c3_soal_6_cadangan

        "Reformasi (1998–sekarang)":
            hide screen timer_screen
            hide screen soal_panel
            $ fase3_benar_c3 += 1
            $ quiz_score_c3  += 1
            show screen feedback_screen("berhasil")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            k "REFORMASI! Era yang menghapus Dwifungsi, membuka kebebasan pers,"
            k "dan memungkinkan pemilu multipartai!"
            k "INI SERANGANKU YANG TERAKHIR UNTUKMU, SENGKUNI!!!"
            hide k_angrytalk
            play sound "audio/backsound/chapter 3/Sword, stone-yoyosound.com.mp3"
            jump boss_sengkuni_menang

label c3_soal_6_cadangan:
    show screen soal_cadangan_panel(
        nomor="C6",
        tema="Python – range()",
        kode="",
        pertanyaan="Fungsi range(2, 10, 3) menghasilkan urutan angka…"
    )

    menu:
        "2, 5, 8, 11":
            hide screen soal_cadangan_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "11 sudah melewati batas 10! range tidak termasuk nilai stop!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            a "range(start, stop, step) — nilai stop tidak termasuk!"
            hide a_talk
            jump c3_soal_6_cadangan

        "2, 5, 8":
            hide screen soal_cadangan_panel
            $ fase3_benar_c3 += 1
            $ quiz_score_c3  += 1
            show screen feedback_screen("berhasil")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            k "2, 5, 8! Mulai dari 2, tambah 3, berhenti sebelum 10!"
            k "Ini pukulan terakhirku untukmu Sengkuni!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3) with dissolve
            a "Tepat! Sekarang HABISI DIA!"
            hide a_talk
            jump boss_sengkuni_menang

        "3, 6, 9":
            hide screen soal_cadangan_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "Mulai dari 2, bukan 3!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            a "start = 2, bukan 3! Perhatikan argumen pertama range!"
            hide a_talk
            jump c3_soal_6_cadangan

        "2, 4, 6, 8":
            hide screen soal_cadangan_panel
            show screen feedback_screen("salah")
            pause 1.6
            hide screen feedback_screen
            show k_angrytalk at Position(xalign=0.5, yalign=0.3), lompat_kaget with dissolve
            k "step-nya 3, bukan 2! Itu beda range!"
            hide k_angrytalk
            show a_talk at Position(xalign=0.5, yalign=0.3), getar with dissolve
            a "range(2,10,3) berarti tambah 3 setiap langkah, bukan 2!"
            hide a_talk
            jump c3_soal_6_cadangan

## ── SENGKUNI KALAH ────────────────────────────────────────────

label boss_sengkuni_menang:
    hide screen radar_roh_screen
    hide screen timer_screen
    hide screen state_roh_screen
    stop music fadeout 0.5

    scene bg_c3_wara_serang with dissolve
    play sound "audio/backsound/chapter 3/Sword, stone-yoyosound.com.mp3"

    nr "wara kembali meluncurkan serangan terakhirnya tepat ke inti tubuh sengkuni."

    sk "AGHHHH tidak mungkin"

    play sound "audio/backsound/chapter 3/liecio-noise-machine-190205.mp3"
    show effect_3 at truecenter with dissolve
    $ renpy.pause(3.0, hard=True)
    scene bg_c3_sengkuni_kalah with dissolve

    play sound "audio/backsound/chapter 3/nastelbom-intense-453507.mp3" fadein 0.5
    nr "tubuh sengkuni langsung hancur menjadi serpihan ungu yang perlahan menghilang dari arena."
    nr "arena akhirnya kembali sunyi setelah tubuh sengkuni hancur menjadi serpihan ungu yang perlahan menghilang di udara."


    k "huhhh,{w=0.6} akhirnya selesai juga…"
    $ renpy.pause(1.0, hard=True)

    stop sound fadeout 1.0

    scene bg_c3_new_lawan_sengkuni with dissolve
    ## ── Jebakan Terakhir Sengkuni: Racun ─────────────────────
    nr "baru saja mereka ingin melanjutkan perjalanan, tiba tiba terdengar suara kecil dari dinding tepat di depan wara."
    play sound "audio/sfx/chapter 3/13suara. sharp projectile.mp3"
    pause 1.0
    nr "Dalam sekejap, sebuah jarum panjang langsung melesat cepat ke arah tubuh wara."
    nr "di ujung jarum itu terdapat cairan hitam pekat yang bergerak aneh seperti racun hidup."

    play sound "audio/sfx/chapter 3/13.suara Metal slicing air.mp3"

    show a_talk at Position(xalign=0.5, yalign=0.3), getar with dissolve
    a "WARA!!!"
    hide a_talk

    nr "tanpa pikir panjang AS-LEEN langsung menghadang jarum itu dengan tubuhnya sendiri."

    show k_angrytalk at Position(xalign=0.5, yalign=0.3), getar with dissolve
    k "AS-LEEN!!"
    hide k_angrytalk

    pause 1.0

    scene bg_c3_asleen_racun with dissolve
    play music "audio/mixing dan mastering/chapter 3/(5) ASLEEN_TERKENA_RACUN__ENDING_DIGENDONG.mp3" fadein 0.5
    play sound "audio/sfx/chapter 3/14.suara heavy breathing.mp3"
    nr "jarum itu menancap di lengan AS-LEEN."
    nr "cairan hitamnya langsung menyebar pelan seperti glitch gelap di tubuhnya."
    nr "cahaya di tubuh AS-LEEN mulai berkedip tidak stabil."
    nr "wara langsung menahan tubuh AS-LEEN sebelum jatuh."

    scene bg_c3_new_asleen_racun with dissolve

    show k_angrytalk at Position(xalign=0.5, yalign=0.3), getar with dissolve
    k "AS-LEEN?!"
    k "jadi ini jebakan terakhir si sengkuni…"
    hide k_angrytalk

    show a_poisoned_talk at Position(xalign=0.5, yalign=0.3), getar with dissolve
    play sound "audio/sfx/chapter 3/14.suara heavy breathing.mp3"
    a "iyaa waraa, sepertinya cairan itu adalah corrupt poison."
    a "jika menyebar terlalu jauh, data dalam tubuhku bisa rusak sedikit demi sedikit"
    hide a_poisoned_talk
    stop sound

    nr "wara langsung melihat glitch hitam yang perlahan bergerak di lengan AS-LEEN."
    nr "wajahnya mulai terlihat khawatir."

    show k_think at Position(xalign=0.5, yalign=0.3), getar with dissolve
    k "kalau data kamu rusak… berarti…"
    hide k_think

    play sound "audio/sfx/chapter 3/14.suara heavy breathing.mp3"
    show a_poisoned_talk at Position(xalign=0.5, yalign=0.3) with dissolve
    a "kemungkinan terburuknya… kamu tidak akan bisa melihatku lagi."
    hide a_poisoned_talk
    stop sound

    nr "untuk sesaat wara langsung terdiam."

    show k_talk at Position(xalign=0.5, yalign=0.3) with dissolve
    k "…terus gimana cara ngobatinnya? pasti masih ada cara kan?"
    hide k_talk

    nr "AS-LEEN memejamkan matanya beberapa detik seperti membaca sesuatu dari sistemnya sendiri."

    play sound "audio/backsound/chapter 3/ai scanning.mp3"
    pause 2.0

    show a_poisoned_talk at Position(xalign=0.5, yalign=0.3) with dissolve
    a "masih ada cara menetralkannya."
    a "ada bunga anggrek data di area berikutnya… bunga itu bisa menghentikan corrupt poison ini."
    hide a_poisoned_talk

    show k_normal at Position(xalign=0.5, yalign=0.3), getar with dissolve
    k "yaudah,{w=0.3} kita cari sekarang."
    hide k_normal

    nr "AS-LEEN mencoba berjalan sendiri, namun tubuhnya sedikit goyah."
    nr "wara langsung membalikkan tubuhnya lalu jongkok di depan AS-LEEN."

    show k_talk at Position(xalign=0.5, yalign=0.3) with dissolve
    k "udah,{w=0.3} sini naik aja."
    k "aku gak mau kondisi kamu makin parah gara gara dipaksa jalan sendiri."
    hide k_talk

    show a_poisoned_talk at Position(xalign=0.5, yalign=0.3) with dissolve
    a "baiklah."
    hide a_poisoned_talk

    scene bg_c3_gendong with dissolve
    play sound "audio/sfx/chapter 3/7.suara soft cloth movement.mp3"

    nr "wara langsung menggendong AS-LEEN di punggungnya lalu mengikat tubuhnya menggunakan kain panjang agar tetap aman selama perjalanan."
    nr "setelah itu wara kembali melangkah masuk ke lorong berikutnya sambil membawa AS-LEEN di punggungnya,"
    nr "sementara glitch hitam di lengan AS-LEEN perlahan terus menyebar sedikit demi sedikit."

    jump chapter3_ending

## ── Waktu Habis ──────────────────────────────────────────────

label waktu_habis_boss_c3:
    hide screen timer_screen
    hide screen radar_roh_screen
    hide screen state_roh_screen
    hide screen soal_panel
    hide screen soal_cadangan_panel
    $ renpy.block_rollback()

    call screen kalah_boss_screen()

    if _return == "restart":
        jump boss_sengkuni_fase3_retry
    else:
        jump chapter_select_screen

## ── Chapter 3 Ending ─────────────────────────────────────────

label chapter3_ending:
    stop music fadeout 1.5
    stop sound fadeout 1.0
    scene bg_c3_gendong with dissolve
    play music "audio/backsound/chapter 3/paulyudin-romantic-dreams-155789.mp3" fadein 2.0

    nr "── CHAPTER 3 SELESAI ──"
    nr "\"Jebakan di Balik Ketenangan\""

    nr "AS-LEEN terluka. Perjalanan Kreswara semakin berat."
    nr "Boss berikutnya: Duryodana — Penguasa Terakhir Dunia Hybrid."
    nr "Sampai jumpa di Chapter 4: Master Sejati."

    pause 1.5
    stop music fadeout 2.0
    scene black with Dissolve(2.0)
    pause 1.0

    $ persistent.chapter4_unlocked = True
    jump chapter_select_screen
