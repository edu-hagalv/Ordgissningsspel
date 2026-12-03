import random as rand

ord_ = ["yxa", "kameleont", "jazzmusik", "yoghurt", "lyx", "fotboll"
    "vederkvickelse", "oförvitlig", "obskyr", "förnumstig", "vederstygglig",
    "kontradiktion", "ambivalent", "prokrastinera", "perplex", "prekär",
    "excentrisk", "obsolet", "retorik", "förbehållsam", "lakonisk",
    "förklenande", "idiosynkratisk", "kontemplera", "subtil", "perifer",
    "antites", "paradox", "inkonsekvent", "desillusionerad", "melankolisk",
    "försåtlig", "besynnerlig", "vedertagen", "överhängande", "förhärskande",
    "tillkortakommande", "förvillelse", "förnimmelse", "misshaglig", "oförsonlig",
    "efemär", "prekognition", "förkovran", "tillintetgöra", "försumbar",
    "oumbärlig", "förevändning", "förbehåll", "förvanskning", "godtycklig",
    "hänsynslös", "förtrytelse", "förargelse", "vidlyftig", "omständlig",
    "tvetydig", "förtegen", "högtravande", "mångfacetterad", "genomgripande",
    "föreställningsförmåga", "vedermöda", "förskansning", "obestridlig", "förgänglig",
    "förkroppsliga", "åskådliggöra", "försumlighet", "inskränkt", "självförhärligande",
    "förnäm", "oförklarlig", "till synes", "konsekvent", "diskrepans",
    "fragmentarisk", "perception", "intrikat", "komplexitet", "resonemang",
    "förförståelse", "eftertänksam", "självbespegling", "omdömesgill", "förhastad",
    "vidskeplig", "obarmhärtig", "förbehållslös", "oförtruten", "oupphörlig",
    "tillförlitlighet", "genmäle", "förvillelse", "illavarslande", "anspråkslös",
    "beskaffenhet", "tillmötesgående", "förutsättningslös", "motsägelsefull",
    "omvälvande", "ofrånkomlig", "förkovra", "eftertanke", "svårbegriplig",]   #alla ord som kan dyka upp i en lista

val = ["ja", "nej"] 
spela_igen = "ja"      #variabel för att spela igen
alfabet = "abcdefghijklmnopqrstuvwxyzåäö"     # alla bokstäver som kan användas

while spela_igen == "ja":   # skapar en loop där man kan spela igen så länge variabeln spela_igen är True.
    hemligt_ord = rand.choice(ord_)    # Väljer ut ett slumpmäsigt ord från listan ovanför.
    dolt_ord = ["*"] * len(hemligt_ord)  # visar det dolda ordet som stjärnan.
    försök = 7               #antal bokstäver man kan gissa fel innan man förlorat.
    fel_gissningar = []         #alla bokstäver i en lista som fylls på medans man kör genom .append
    print(f"Du ska gissa ett ord på {len(hemligt_ord)} bokstäver\n------------------------------------\n")   #printar ut hur många tecken det är i ordet

    while försök > 0 and "*" in dolt_ord:      #En loop som är igång så länge som försök är över 0 eller ifall det finns * i dolt_ord
        print("".join(dolt_ord))   # Detta binder ihop alla delar i "dolt_ord"
        print(f"Antal försök: {försök}")   #visar antalet försök
        print(f"Felgissningar: {fel_gissningar}")   #visar alla misslyckade gissningar
       
        gissning = input("Gissa en bokstav: ").lower()   #visar det användaren skriver och sparar det i bara små bokstäver
        print("--------------------\n")
       
        
      # Kontrollerar att spelaren bara skriver in en giltig bokstav.
        if len(gissning) != 1 or gissning not in alfabet:
            print("Ogiltig input! Försök vänligen igen: ")

        # Kontrollerar om spelaren redan har gissat på bokstaven.
        elif gissning in fel_gissningar or gissning in dolt_ord:
            print("Du har redan gissat på den bokstaven!\n")

        # Kontrollerar om bokstaven finns i det hemliga ordet.
        elif gissning in hemligt_ord:
            # Går igenom varje position i det hemliga ordet.
            for i in range(len(hemligt_ord)):
                # Om bokstaven finns på den aktuella positionen visas den.
                if hemligt_ord[i] == gissning:
                    dolt_ord[i] = gissning  # Byter ut stjärnan mot den rätta bokstaven.

        else:
            fel_gissningar.append(gissning)  # Lägger till den felaktiga bokstaven i listan.
            försök = försök - 1  # Minskar antalet försök med ett.

    # Kontrollerar om spelaren har lyckats gissa hela ordet.
    if "*" not in dolt_ord:
        print(f"Grattis, du vann! Ordet var: {hemligt_ord}\n")
    else:
        print(f"Du förlorade! Ordet var: {hemligt_ord}\n")

    # Frågar spelaren om den vill starta ett nytt spel.
    spela_igen = input("Vill du spela igen? (ja/nej): ").lower()
    while spela_igen not in val:         # en loop för ifall användaren skriver in en fel input
        spela_igen = input("\nVill du spela igen? (ja/nej): ").lower()   #ställer frågan så länge while-loopen är aktiv