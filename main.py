# PYTHON PROJECT 02

# PERSONAL CHAT ASSISTANT

#  AI STUDY BUDDY # NAME = " Z "

print ("\n!!!...WELCOME TO YOUR AI STUDY BUDDY CHAT BOT...!!!\n")

print ("❤️😇🤖... I AM Z YOUR PERSONAL AI ASSISTANT...🤖😇❤️\n")

print("!!...You can ask me basic question, Tpye 'Bye' to exit...!!\n")

# Chatbot Memory Creation [Dictionary of response ]

responses = {
    "hello" : "Hii There..! , How can I help you today..??",

    "who are you" : "I'm Z your personal AI Assistant..!",

    "can you help me prepare for my data science exam" : "Of course! Which topics are included in your syllabus",
    "statistics, python, and machine learning basics" : "Let's start with Statistics. Can you tell me what mean, median, and mode are?",
    "what is python" : "Python is a high-level, interpreted programming language known for its exceptional code readability, simple English-like syntax, and versatility. Created by Guido van Rossum and released in 1991, Python has become one of the most dominant languages in the technology industry. It is heavily used in fields such as data science, artificial intelligence, web development, and automation.",
    "what is a python list?" :  "A list is a collection that can store multiple items in a single variable. Example: [1, 2, 3, 4]",
    "can i change values inside a list?" : "Yes. Lists are mutable, meaning you can modify, add, or remove elements.",
    "i don't understand machine learning." : "That's okay. Think of machine learning as teaching a computer to learn patterns from data instead of giving it explicit instructions.",
    "can you give me an example?" :  "Sure! Email spam detection is a common example. The model learns from examples of spam and non-spam emails.",
    "i am feeling stressed about exams." : "Try breaking your study sessions into smaller tasks and focus on one topic at a time. Which subject is causing the most difficulty?",
    "bye" : "Thank You ❤️ ❤️ For Use Me.. Visit Again..!!❤️ ❤️"
} 

# Method / Functions to get response of ChatBot

def getResposeOfbot(UserQuestion):

    UserQuestion = UserQuestion.lower()

    for eachKey in responses :
        if eachKey in UserQuestion:
            return responses[eachKey]
        
    return("At present I'm unable to give answer of your question. Currently, I'm in developing mode.. 🤪 😝 ")
    
# Take input from the user 


while True:

    UserInput = input("User : ")

    reply = getResposeOfbot(UserInput)

    print("AI ChatBot : ",reply)

    if "bye" in UserInput.lower():

        break



