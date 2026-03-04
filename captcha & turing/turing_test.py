#se24ucse112
import random

#human like responses
def human_agent(message):
    responses = [
        "That's interesting!",
        "I totally agree with you.",
        "Can you explain that more?",
        "I feel the same way sometimes."
    ]
    return random.choice(responses)

#simple AI bot
def ai_agent(message):
    if "hello" in message.lower():
        return "Hello! How are you today?"
    elif "how are you" in message.lower():
        return "I am functioning properly."
    else:
        return "Tell me more about that."

#turing test siuimulation
def turing_test():
    agents = [human_agent, ai_agent]
    random.shuffle(agents)

    print("Judge: Start conversation (type 'exit' to stop)")
    while True:
        msg = input("Judge: ")
        if msg.lower() == "exit":
            break

        response = agents[0](msg)
        print("Response:", response)

    guess = input("Judge: Was it Human or AI? ")
    actual = "Human" if agents[0] == human_agent else "AI"

    print("Actual:", actual)
    if guess.lower() == actual.lower():
        print("Correct Guess!")
    else:
        print("Wrong Guess! Machine fooled you!")

turing_test()