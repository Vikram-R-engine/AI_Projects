# Project config
import google.generativeai as genai

#configure api key with genai
genai.configure(api_key="AIzaSyAQjfYOhy1_2kdn38JFgDP8o8LPMJaphtE")

#mention the model about to be used
apple = genai.GenerativeModel("gemini-2.5-flash")

#tell it to store chat history in this variable
chatLog = apple.start_chat(history=[])

#first message from bot, no need to repeat this every response
print("Hi, im apple")
#infinite loop
while True:
    #store user input in this variable
    user_input = input("User : ")

    #break condition for ending while loop
    if user_input.lower() =="bye":

        break
    #store bot response in this variable
    response = chatLog.send_message(user_input)
    #print bot reply
    print("Apple : ", response.text)
