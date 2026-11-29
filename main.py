
print("=" * 45)
print("          WELCOME TO NAIJALINGUA")
print("       Indigenous Language Dictionary")
print("=" * 45)

while True:
    print("\nChoose a language:")
    print("1. Igbo")
    print("2. Igala")
    print("3. Yoruba")
    print("4. Edo")
    print("5. Hausa")
    print("0. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":
        import igbo
    elif choice == "2":
        import igala
    elif choice == "3":
        import yoruba
    elif choice == "4":
        import edo
    elif choice == "5":
        import hausa
    elif choice == "0":
        print("\nThank you for using NaijaLingua!")
        break
    else:
        print("\nInvalid choice. Please select from 0 to 5.")
