# The script of the game goes in this file.

# Declare characters used by this game.

# The game starts here.

# The script of the game goes in this file.

# The game starts here.
label splashscreen:

    scene black

    pause 1.0

    $ renpy.movie_cutscene("video/intro (1).webm")

    scene black with dissolve

    pause 0.5

    return

label start:

    return


################################################################################
## Chapter 1
################################################################################

label chapter_1:

    scene bg_desa
    with fade

    jump chapter1_full


################################################################################
## Chapter 2
################################################################################

label chapter_2:

    "Chapter 2 - Bayangan di Hutan"


    jump chapter2_full


################################################################################
## Chapter 3
################################################################################

label chapter_3:
    
    $ _skipping = False
    play music "audio/backsound/chapter 3/delosound-emotional-violin-strings-453280.mp3"
    scene bg_panggung_dimensi_lain with fade
    "Chapter 3 - Rahasia Kuil" with dissolve
    $ renpy.pause(1.0, hard=True)
    $ _skipping = True
    jump chapter3_full


################################################################################
## Chapter 4
################################################################################

label chapter_4:

    "Chapter 4 - Pertempuran Jiwa"
    "Konten chapter 4 belum ditambahkan."

    return