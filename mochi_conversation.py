
from mochi_listen import listen
from mochi_brain import get_reply
from mochi_voice import speak

messages = []

print("✨ Mochi is sleeping. Say 'Hey Mochi' to wake him up!")

while True:
    try:
        heard = listen()

        if not heard:
            continue

        text = heard.lower().strip()

        if not any(word in text for word in ["hey mochi", "hi mochi", "hey moti", "hi moti"]):
            continue

        command = text

        for word in ["hey mochi", "hi mochi", "hey moti", "hi moti"]:
            if word in command:
                command = command.replace(word, "", 1).strip()
                break

        speak("Hey! I'm listening.")

        if command:
            messages.append({"role": "user", "content": command})
            reply = get_reply(messages)
            messages.append({"role": "assistant", "content": reply})
            print("Mochi:", reply)
            speak(reply)

        while True:
            heard = listen()

            if not heard:
                continue

            command = heard.strip()
            text = command.lower()

            if any(word in text for word in [
    "goodbye",
    "bye",
    "goodbye mochi",
    "bye mochi"
]):
                speak("See you later! I'll be here when you need me.")
                messages = []
                print("Mochi is sleeping.")
                break

            messages.append({"role": "user", "content": command})

            reply = get_reply(messages)
            messages.append({"role": "assistant", "content": reply})

            print("Mochi:", reply)
            speak(reply)

    except KeyboardInterrupt:
        print("\nMochi is going to sleep. Bye!")
        break

    except Exception as error:
        print("Something went wrong:", error)
        speak("Oops! Something went wrong. Let's try again.")