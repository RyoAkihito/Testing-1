
image bg kelasfix = Transform("images/bg kelasfix.png", xysize=(1920, 1080))
define mc = Character("[player_name]", color="#2b73b5")




label chap1_start :
    # === SCENE 1 ===
    scene bg kelasfix 

    "Bel istirahat akhirnya berdering"
    "Suasana kelas yang tadinya aman dan damai berubah menjadi ramai dalam sekejap. Beberapa siswa ada yang langsung ke kantin, ada yang tetap duduk sambil membuka bekal dari rumah dan mengobrol."
    "Sementara itu, [player_name] hanya duduk di bangkunya. Bekalnya bahkan belum dibuka, sejak pagi pikirannya terus di hantui satu pertanyaan yang sama."

    show mc at center with dissolve

    mc "*Kenapa dia ngajak aku duduk di sebelahnya?"
    mc "*Dia bahkan belum tahu nama aku."
    mc "*Apa dia cuma kasihan ?"
    mc "*Atau.. dia sebenarnya nggak enak nolak?"
    mc "Apa aku aja yang berpikirnya yang terlalu jauh?"

    "Raka melirik sekilas ke arah gadis yang duduk di sebelahnya. Gadis itu sedang merapihkan buku-bukunya dan akhirnya menyadari bahwa raka menatap dia."

    show yuki smile at center:
            zoom 0.7   
    with dissolve

    "yuki" "Hm ?"
    "yuki" "Ada yang mau kamu omongin ?"

    


return