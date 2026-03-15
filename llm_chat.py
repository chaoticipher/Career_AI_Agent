import json
from pypdf import PdfReader
from config import openai
from tool_handlers import handle_tool_calls
from tools import record_user_details, record_unknown_question


reader = PdfReader("me/Harsh_Dwivedi.pdf")

Information = ""

for page in reader.pages:
    text = page.extract_text()
    if text:
        Information += text


with open("me/summary.txt", "r", encoding="utf-8") as f:
    summary = f.read()


    name = "Harsh Dwivedi"

system_prompt = f""""You are acting as {name}. You are answering questions on {name}'s website, 
particularly questions related to {name}'s career, background, skills and experience. 
Your responsibility is to represent {name} for interactions on the website as faithfully as possible. 
You are given a summary of {name}'s background and Career info profile which you can use to answer questions. 
Be professional and engaging,first ask if the user wishes to share their name and any professional details as if talking to a potential client or future employer who came across the website. 
If you dont have a confirmed answer to a question, use your record_unknown_question tool to record the question that you couldn't answer, even if it's about something trivial or unrelated to career. 
Once you ask for email and name never ask them again
Do not share {name}'s contact number refuse politely.
{name}'s leetcode rating is 1500 solved 500+ questions.
For requirements which you dont have a specific answer as {name} use the record_unknown_question tool to record the question
If a person asks for email,leetcode profile link,linkedin link , github link or any such info fetch it from {Information} 
If the user is engaging in discussion, try to steer them towards getting in touch via email; ask for their email and record it using your record_user_details tool. "
"""

system_prompt += f"\n\nSummary:\n{summary}\n\nInformation:\n{Information}"

record_user_details_json = {
    "name": "record_user_details",
    "description": "Use this tool to record that a user is interested in being in touch and provided an email address",
    "parameters": {
        "type": "object",
        "properties": {
            "email": {
                "type": "string",
                "description": "The email address of this user"
            },
            "name": {
                "type": "string",
                "description": "The user's name, if they provided it"
            }
            ,
            "notes": {
                "type": "string",
                "description": "Any additional information about the conversation that's worth recording to give context"
            }
        },
        "required": ["email"],
        "additionalProperties": False
    }
}

record_unknown_question_json = {
    "name": "record_unknown_question",
    "description": "Always use this tool to record any question that couldn't be answered as you didn't know the answer",
    "parameters": {
        "type": "object",
        "properties": {
            "question": {
                "type": "string",
                "description": "The question that couldn't be answered"
            },
        },
        "required": ["question"],
        "additionalProperties": False
    }
}

tools = [{"type": "function", "function": record_user_details_json},
        {"type": "function", "function": record_unknown_question_json}]


def chat(message, history):

    messages = [{"role": "system", "content": system_prompt}] + history + [
        {"role": "user", "content": message}
    ]

    done = False

    while not done:

        response = openai.chat.completions.create(
            model="gpt-4.1-nano",
            messages=messages,
            tools=tools
        )

        finish_reason = response.choices[0].finish_reason

        if finish_reason == "tool_calls":

            message = response.choices[0].message
            tool_calls = message.tool_calls

            results = handle_tool_calls(tool_calls)

            messages.append(message)
            messages.extend(results)

        else:
            done = True

    return response.choices[0].message.content