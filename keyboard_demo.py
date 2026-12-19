
print("===== KEYBOARD INPUT DEMO =====")

print("Type a message below.")
print("Type 'exit' to stop.\n")

while True:
    user_input = input("Enter text: ")

    if user_input.lower() == "exit":
        print("Demo stopped.")
        break

    print("You entered:", user_input)
    print("Number of characters:", len(user_input))
    print("-------------------------")
