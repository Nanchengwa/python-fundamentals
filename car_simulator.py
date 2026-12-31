started = False

while True:
    text = input("> ").upper()

    if text == "HELP":
        print("""start - to start the car
stop - to stop the car
quit - to exit""")
    elif text == "START":
        if started:
            print("Car is already started!")
        else:
            started = True
            print("Car started... ready to go!")
    elif text == "STOP":
        if not started:
            print("Car is already stopped!")
        else:
            started = False
            print("Car stopped.")
    elif text == "QUIT":
        break
    else:
        print("I don't understand that...")
