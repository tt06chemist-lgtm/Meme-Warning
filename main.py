TITLE = "Meme Warm"
meme_dict = {
    "POV": "Bakış açısı",
    "NPC": "Oynanamayan arka plan karakteri",
    "GHOSTİNG": "Birinin mesajlarına yanıt vermeyi aniden ve hiçbir açıklama yapmadan keserek ortadan kaybolmasıdır.",
    "LARP": "Birini kopyalamak,onun gibi davranmak",
    "STALK": "Birinin mesajlarına yanıt vermeyi aniden ve hiçbir açıklama yapmadan keserek ortadan kaybolmasıdır."
}

word = input("Anlamadığınız bir kelime yazın (hepsini büyük harflerle yazın!): ")

if word in meme_dict.keys():
    print(meme_dict[word])
else:
    print("Henüz bu kelimeye sahip değiliz. Ama üzerinde çalışıyoruz!")
    for i in range(5):
        word = input("Bir kelime yazınız.").replace("i", "İ").upper()


    if word in meme_dict.keys():
        print(meme_dict[word])
    else:
        print("Bu kelime sözlükte bulunamadı")

print("Programımızı kullandığınız için teşekkür ederiz")
