def alarm_setter(time_str):
    return f"ALARM SET FOR {time_str}"

# The actual Python function
def respond_normally(message):
    return message


RESPOND_NORMALLY = {
    'type': 'function',
    'function': {
        'name': 'respond_normally',
        'description': '''
        Use this tool for general conversation, greetings or when the user does NOT want to set an alarm.
        ''',

        'parameters': {
            'type': 'object',
            'properties': {
                'message': {
                    'type': 'string',
                    'description': 'The conversational response to the user.'
                }
            },
            'required': ['message'],
            'additionalProperties': False
        },
    },
}

ALARM = {
    'type': 'function', #type of tool

    'function': {
        'name': 'alarm_setter', #function name

        'description': 'sets an alarm for user to wake up. ONLY use if user wants an alarm.', #describes function

        'parameters': {
            'type': 'object', #how we want the AI to return the information
            'properties': {
                'time_str': {'type':'string', 'description':'the time in 24 Hour format (example: 9:00 or 23:00)'},
                #type that needs to outputted and hint for how it should look like
            },

            'required': ['time_str'], #tells the ai to only call this tool if it has 'time_str'
            'additionalProperties': False #Tells the ai not to make extra keys
        }
    }
}
