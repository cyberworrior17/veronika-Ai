# ======================================
# Veronica AI
# Created by: lecis_world
# Instagram: @lecis_world
# ======================================

def veronica_intro():
    print("=" * 40)
    print("🤖 HELLO, I AM VERONICA AI")
    print("=" * 40)
    print("I am an Artificial Intelligence")
    print("Developed and trained by lecis_world 🌍")
    print()
    print("📢 For updates, projects and new AI tools")
    print("👉 Please follow on Instagram:")
    print("📸 @lecis_world")
    print("=" * 40)


def veronica_chat():
    print("\nVeronica AI is now active...")
    print("Type 'exit' to quit\n")

    while True:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            print("\nVeronica AI: Goodbye 👋 Stay smart!")
            break

        elif "who are you" in user_input.lower():
            print("Veronica AI: I am Veronica AI, created by lecis_world.")

        elif "creator" in user_input.lower():
            print("Veronica AI: I was developed by lecis_world. Follow @lecis_world on Instagram.")

        elif "instagram" in user_input.lower():
            print("Veronica AI: Follow my creator on Instagram 👉 @lecis_world")

        else:
            print("Veronica AI: I am still learning. Ask me something else 🤖")


if __name__ == "__main__":
    veronica_intro()
    veronica_chat()
