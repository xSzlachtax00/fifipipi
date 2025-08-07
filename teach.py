import time
def animacja():
    ani = ["🎉", "✨", "🌟", "🎊", "🎇"]
    for znak in ani:
        print(znak * 10)
        time.sleep(1)
                     # krótsze czekanie, możesz zmienić
    print("gratulucje godne medalu 🎉")

    def kosz():
        gwiozda = ["🎇", "🎇"]
        for lopa in gwiozda:
            print(lopa * 10)
            time.sleep(1)
    print("chuj ci w dupe")

# Pytamy użytkownika o kolor włosów:
odpowiedz = input("Podaj kolor włosów (np. biały, czarny): ").strip().lower()



if odpowiedz == "biały":
    animacja()
else: print("❌ Zła odpowiedź!")
kosz()