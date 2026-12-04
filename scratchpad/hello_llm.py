import sys
from openai import OpenAI
client = OpenAI() ## Importing the OPENAI Clint




def ask(question: str, model: str = "gpt-4o-mini", temperature: float = 0.7) -> str:
   """Single LLM call. Returns the assistant's reply"""
   response = client.chat.completions.create(
       model=model,
       temperature=temperature,
       messages=[
           {"role": "system", "content" : "You are a yoga instructor"},
           {"role": "user", "content": question},
       ],
   )
   return response.choices[0].message.content


if __name__ == "__main__":
   if len(sys.argv) < 2:
       print("Usage: python hello_llm.py 'type your question' ")
       sys.exit(1)
   question = sys.argv[1]
   answer = ask(question)
   print(answer)
