import os
from groq import Groq
from dotenv import load_dotenv
load_dotenv()
#
def main():
    print("Hello from Sunil Saxena!\n\n")
    #Get my KEY
    client = Groq(api_key=os.getenv("MY_GROQ_KEY"))
    while True:
        user_input = input("You: ")
        if user_input.lower() =="exit":
            break
        response = client.chat.completions.create(
            model = os.getenv("MY_MODEL"),
            messages = [
                {"role":"user", "content":user_input}, 
                {"role":"system","content":""}
                ],
            temperature=0.2
        ) 
        print(f"Sunil: {response.choices[0].message.content}")
        print("---------------------\n")


if __name__ == "__main__":
    main()
