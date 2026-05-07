blacklist = ["import", "exec", "eval", "os", "open", "read", "system", "module", "write", "."]

def jail():
    while True:
        try:
            userInput = input(">>> ")

            for word in blacklist:
                if word in userInput:
                    print("Bad input detected!")
                    break

            else:
                exec(userInput, {"blacklist": blacklist, "print": print})

        except Exception as e:
            print("Error:", e)

if __name__ == "__main__": jail()