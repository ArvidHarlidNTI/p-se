p = []

while True:
    user_input = input("[V] Visa innehållet i påsen\n[S] Spara i påsen\n[F] Leta (finns) i påsen\n[Q] Avsluta programmet\n").lower()
    if user_input == "v":
        if not p:
            print("\nDet finns inget i påsen.\n")
        else:
            print("I påsen finns det: ", end="")
            for i in p:
                print(i," ", end="")
            print()
    elif user_input == "s":
        p.append(input("Vad vill du lägga in i påsen?\n"))
        print(f"{p[-1]} har sparats!")
    elif user_input == "f":
        search = input("Vad letar du efter?\n").lower()
        if search in [i.lower() for i in p]:
            print(f"Hittade {search}!")
        else:
            print(f"Hittade inte {search}.")
    elif user_input == "q":
        break
    else:
        print("Error: ej valid command.")