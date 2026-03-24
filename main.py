import gradio as gr
import requests

API_URL = "http://localhost:11434/"

messages = [
    {"role": "system", "content": "You Are A Helpful Assistant"}
]

def chat(usrInput):
    global messages

    messages.append({"role": "user", "content": usrInput})

    response = requests.post(API_URL + "api/chat", json={"model": "mistral", "messages": messages, "stream": False})

    try:
        result = response.json()
        reply = result["message"]["content"]
    except Exception:
        print("RAW RESPONSE:\n", response.text)
        
        if "data:" in response.text:
            lines = response.text.split("\n")
            for line in lines:
                if line.startswith("data:") and "{" in line:
                    try:
                        import json
                        data = json.loads(line.replace("data: ", ""))
                        reply = data["message"]["content"]
                        break
                    except:
                        continue
            else:
                reply = "Error: Couldn't Parse Streaming Response"
        else:
            reply = response.text

    messages.append({"role": "assistant", "content": reply})
    return reply


interface = gr.Interface(
    fn=chat,
    inputs=gr.Textbox(label="Your Message"),
    outputs=gr.Textbox(label="Bot Reply"),
    title="Simple Chatbot",
)

interface.launch()