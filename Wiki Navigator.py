import wikipedia
lng = input('Ülke kodunu girin(tr,uk ...): ')

wikipedia.set_lang(lng)
question = input('>>>>>Sorunuz>>>> ')
if  "özet" in question:
    try:
        tamsoru = question.replace("özet","")
        summy = wikipedia.summary(tamsoru)
        print(summy)

    except wikipedia.exceptions.PageError:
        print("Böyle bir sayfa yok. Daha detaylı bir başlık giriniz.")
    except wikipedia.exceptions.DisambiguationError as e:
        print("Çok anlamlı kelime. Bunlardan birini deneyin:  ",)
        print(e.options)



else:
    try:
        summy=wikipedia.page(question).content
        print(summy)
    except wikipedia.exceptions.PageError:
        print("Böyle bir sayfa yok. Daha detaylı bir başlık giriniz.")
    except wikipedia.exceptions.DisambiguationError as e:
        print("Çok anlamlı kelime. Bunlardan birini deneyin:  ",)
        print(e.options)
savin = int(input(""
                  ""
                  "********Kaydetmek ister misniz? (hayır için 1, varolan dosayaya kaydetmek için 2, yeni dosyaya kaydetmek için 3)"))
if savin==2:
    yol = input("kaydedilecek yeri girin")
    with open(yol, "a", encoding="utf-8") as f: f.write(summy + "\n")
elif savin==3:
    isim = input("dosya adı girin")
    tamisim = isim + ".txt"
    with open(tamisim, "w", encoding="utf-8") as f:
        f.write(summy + "\n")
else:
    exit(0)