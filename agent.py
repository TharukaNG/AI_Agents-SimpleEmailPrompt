from dotenv import load_dotenv
load_dotenv()
import os
from groq import Groq


def get_genai_response(instructions, knowledge, memory, goals, tools):
    GROQ_API_KEY = os.getenv('GROQ_API_KEY')
    client = Groq(api_key=GROQ_API_KEY)

    commands_string = ""

    for key,value in tools.items():
        commands_string += key
        commands_string += " -> "
        commands_string += value['example']
        commands_string += "\n"

    response = client.chat.completions.create(
        model = 'llama-3.1-8b-instant',
        messages = [{
            'role' : 'user',
            'content': f"""
            Here is the specific task that you are required to complete: '''{instructions}'''
            Here is some additional knowledge you'll need to complete it: '''{knowledge}'''
            Here is some additional memory to give you more background: '''{memory}'''
            Your goal is: '''{goals}'''
            You have access to the following tools that will allow you to ineract with the outside  world:
            '''{commands_string}'''
            #
            """

        }]
    )

    response_content = response.choices[0].message.content
    return response_content


def send_email(to, subject, body):
    print(f"Sending email to {to}:")
    print(f"Subject: {subject}")
    print(f"Content: {body}")

def load_emails(filters):
    pass

commands =  {
        '[SEND_EMAIL]': { 'f': send_email, 'example': '[SEND_EMAIL] | <to email address> | <subject> | <body> -> this sends an email to the specified email to the specified email address. with the subject and body'}
        #'[LOAD_OTHER_EMAILS]': load_emails
        
    }

result = get_genai_response(
    "Write a response to this email: 'Shaun, I'm writing to inform you about the profits drop. You got to do something",
    "This is an email from Bob, my boss.",
    "<Bob and Shaun's email history>", # Load from gmail API
    "Convince Bob that we are working on it",
    commands,
)

def parse_command(response):
    command, *rest = [section.strip() for section in response.split('|')]
    command_details = commands[command]
    function = command_details['f']
    function(*rest)

parse_command(result)

# print(result)