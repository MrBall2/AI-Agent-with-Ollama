from ollama import chat
from tools import ALARM, RESPOND_NORMALLY, respond_normally, alarm_setter #Imports tools


while True:



    text = input("Message:\t") #User input

    response = chat(

        model='llama3.2', #llama3.2 3B version

        messages=[
            #system prompt
            {'role': 'system', 'content': f''' 


                GENERAL CONVERSATION RULES:
                If the user is just saying hello, asking a question, or chatting, or does NOT need an alarm, respond with TEXT. 
                NEVER contract words (example: Don't --> DO NOT).
             
                SETTING ALARM RULES:
                Only use the "alarm_setter" tool if the user explicitly mentions a time to wake up. 
                when using "alarm_setter" ALWAYS change words like "noon" and "eight" into numbers according to the 24 hour format (example 12:00, 24:00).
                Morning - 6:00
                Afternoon - 12:00
                Evening - 18:00

             '''},
            #user message
            {'role': 'user', 'content': text}
            ],
        
        tools = [ALARM, RESPOND_NORMALLY],

        options = {
            'num_predict':356,
            'temperature': 0.2 #quality control (creativity 0-1.5)
        }
    )
    print(f'[DEBUG] {response.message}')

    if response.message.tool_calls: #Checks to see if Llama 3.2 made a tool call
        for call in response.message.tool_calls:
            if call.function.name == 'alarm_setter':
                time_val = call.function.arguments.get('time_str')
                result = alarm_setter(time_val)
                print(result)
            elif call.function.name == 'respond_normally':
                chat_str = call.function.arguments.get('message')
                print(chat_str)
        
    else:       
        print(response.message.content)
