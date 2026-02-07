from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse

app = Flask(__name__)

user_data = {}

@app.route('/whatsapp', methods = ['GET','POST'])
def whatsapp():
    incoming_msg = request.values.get('Body', '').lower()
    sender = request.values.get('From')

    response = MessagingResponse()
    msg = response.message()

    if sender not in user_data:
        user_data[sender] = {'step':0}

    step = user_data[sender]['step']

    if step == 0:
        msg.body('welcome to your first whatsapp bot\n what is your name?')
        user_data[sender]['step'] = 1

    elif step == 1:
        user_data[sender]["name"] = incoming_msg
        msg.body(f"Nice to meet you {incoming_msg}! \nHow old are you?")
        user_data[sender]['step'] = 2

    elif step == 2:
        user_data[sender]['age'] = incoming_msg
        msg.body('Nice! what programming language do you want to learn?')
        user_data[sender]['step'] = 3

    elif step == 3:
        user_data[sender]["language"] = incoming_msg
        msg.body(
            f"Thanks! 🙌\nHere’s what I got:\n"
            f"Name: {user_data[sender]['name']}\n"
            f"Age: {user_data[sender]['age']}\n"
            f"Language: {incoming_msg}\n\n"
            "Type 'restart' to start again "
        )
        user_data[sender]["step"] = 4

    elif incoming_msg == "restart":
        user_data[sender] = {"step": 0}
        msg.body("Bot restarted, Type anything to begin again.")

    else:
        msg.body("Type 'restart' to start again ")

    return str(response)

if __name__ == "__main__":
    app.run(host="0.0.0.0",port=5000,debug=True)




