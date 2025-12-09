import requests
from config import HF_API_KEY

DEFAULT_MODEL="google.pegasus_xsum"

def build_api_url(model_name):
    return f"https://router.huggingface.co/models/{model_name}"

def query(payload,model_name=DEFAULT_MODEL):
    api_url=build_api_url(model_name)
    headers={"Authorization":f"Bearer {HF_API_KEY}"}
    response=requests.post(api_url,headers=headers,json=payload)
    return response.json()

def summarize_text(text,min_length,max_length,model_name=DEFAULT_MODEL):
    payload={
        "input":text,
        "parameters":{"min_length":min_length,"max_length":max_length}
    }

    print("performing AI summarization using model:", model_name)
    result=query(payload,model_name=model_name)

    if isinstance(result,list) and result and "summary_text" in result[0]:
        return result[0]["summary_text"]
    else:
        print("error in summarization", result)
        return None

if __name__=="__main__":
    user_name=input("Welcome to text summarization, what is your name?").strip()
    if not user_name:
        user_name="User"

    print("Welcome", user_name,"Let's give your text a magic!")
    user_text=input("Please enter the text you want to summarize").strip()
    if not user_text:
        print("No text provided, exit")
    else:
        model_choice=input("Please enter the model you want choose, or else press enter to use default model")
        if not model_choice:
            model_choice=DEFAULT_MODEL

        style_choice=input("Type 1 for standard or 2 for enhanced summary").strip()
        if style_choice=="2":
            min_length=80
            max_length=200
            print("Enhance summarization processing...")
        else:
            min_length=50
            max_length=150
            print("Standard summarization processing...")

        summary=summarize_text(user_text,min_length,max_length,model_name=model_choice)
        if summary:
            print("summarized output for ", user_name)
            print(summary)
        else:
            print("Failed to generate summary")