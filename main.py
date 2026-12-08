import os
from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"
)


assistant_name = "Jarvis"


def greet_user():
    print("Hello I am " + assistant_name + "\n")
    print("I am Hakeem's AI assistant\n")
   


def get_user_input():
    user_name = input("What is your name? \n")
    print("Nice to meet you, " + user_name + "\n")
    return user_name


def ask_ai(question):
    print("Jarvis is thinking...")
    print("Computing....", question)

    completion = client.chat.completions.create(
        model="qwen2.5:7b",
        messages=[
            {"role": "user", "content": question}
        ]
    )

    print(":)\n")
    return completion.choices[0].message.content

def process_command(user_name):

    while True:
        command = input("How can I help? ").lower().strip()


        if command in responses:
            print(responses[command])
     

            if command == "goodbye":
              
              break

        else:
            response = ask_ai(command)
            print(response)

responses = {
    "hello": "Hello! How can I help you?",
    "help": "I can help you with questions.",
    "look up the weather": "i cannot do that yet",
    "when will you be complete": "idk beats me lol",
    "goodbye": "Goodbye!"
}
def run_assistant():
    greet_user()
    user_name = get_user_input()
    process_command(user_name)


run_assistant()