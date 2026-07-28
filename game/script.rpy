# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

# define e = Character("Eileen")
image bg lorong = Transform("images/bg lorong.jpg", xysize=(1920, 1080))
image bg kelas = Transform("images/bg kelas.jpg", xysize=(1920, 1080))
image bg kelasfix = Transform("images/bg kelasfix.png", xysize=(1920, 1080))

default player_name = "Raka"

define mc = Character("[player_name]", color="#2b73b5")
# define h1 = Character("Heroine 1", color="#e05286")



# The game starts here.

label start:
    $ player_name = renpy.input("Siapa namamu?", default="Raka")
    
    $ player_name = player_name.strip()

    if player_name == "":
        $ player_name = "Raka"

    jump Monolog

label Monolog:
    # === FRAME 1 ===
    scene bg lorong    
    "Hari pertama masuk sekolah memang selalu ramai. Lorong sekolah dipenuhi suara tawa, orang-orang saling menyapa, dan cerita tentang liburan yang seolah tidak ada habisnya."
    "Tahun lalu bukan tahun yang menyenangkan baginya. Selama kelas sepuluh, ia hampir tidak pernah mengobrol dengan siapa pun. Jangankan punya teman dekat, menyebut namanya saja mungkin masih ada yang lupa."
    
    mc "*Kalau dipikir-pikir... aku benar-benar nggak melakukan apa-apa selama setahun."

    scene bg lorong


    # === FRAME 2 ===
    scene bg pintukelas with dissolve
    show mc at center with dissolve

    "Ia berhenti sebentar di depan pintu kelas. Jantungnya mulai berdebar..."

    mc "Tahun ini harus beda. Walaupun cuma sedikit... aku nggak mau terus jadi orang yang cuma numpang lewat di sekolah ini."
    
    # === FRAME 3 ===
    scene bg kelasfix with fade
    "Begitu masuk, suara obrolan langsung memenuhi telinganya. Ada yang sibuk memilih tempat duduk, ada yang bercanda, ada juga yang baru saling berkenalan. [player_name] hanya berdiri beberapa detik, bingung harus ke mana."
    "[player_name] hanya berdiri beberapa detik, bingung harus ke mana."

    # === FRAME 4 ===
    show yuki smile at center:
            zoom 0.7
    with dissolve
    "yuki" "Eh... kalau belum ada tempat, duduk di sini aja. Sebelahku masih kosong, kok"

    #=== FRAME 5 ===
    mc "…Makasih."
    mc "*Yah... cuma satu kata lagi. Tapi... setidaknya kali ini aku nggak langsung kabur ke bangku paling belakang."

    #=== FRAME 6 ===

    scene bg kelasfix with fade

    "Tanpa ia sadari, dari sudut kelas seseorang sedang memperhatikannya."

    show kurumi smile at center:
            zoom 0.7
    with dissolve

    "Kurumi" "*…Masih sama aja, ya."

    "Senyum kecil muncul di wajahnya, seolah baru saja menemukan seseorang yang sudah lama ia cari."

    jump chap1_start
    

return

    # # Show a background. This uses a placeholder by default, but you can
    # # add a file (named either "bg room.png" or "bg room.jpg") to the
    # # images directory to show it.

    # scene bg room

    # # This shows a character sprite. A placeholder is used, but you can
    # # replace it by adding a file named "eileen happy.png" to the images
    # # directory.

    # show eileen happy

    # # These display lines of dialogue.

    # e "You've created a new Ren'Py game."

    # e "Once you add a story, pictures, and music, you can release it to the world!"

    # # This ends the game.

    # return
