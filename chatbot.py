print("Welcome!Type something to chat with bot. Type BYE to exit!")
while True:
    user_input=input("you:").lower()

    if user_input=="hello" or user_input=="hi":
        print("BOT:HELLO!")
    elif user_input=="how are you":
        print("BOT: I'm good.How are you?")
    elif user_input=="Bye":
        print("BOT: GoodBye")
        break
    else:
        print("BOT: sorry i dont understand")
    