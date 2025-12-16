from chatterbot import ChatBot
from chatterbot.trainers import ListTrainer

chatbot=ChatBot("OG-Master")
conv = [line.strip().rstrip(',') for line in open("chats.txt","r") if line.strip()]
trainer = ListTrainer(chatbot)
trainer.train(conv)
while True:
    query = input("You: ")
    if query.lower() == "exit":
        break
    response = chatbot.get_response(query)
    print("OG-Master:", response)