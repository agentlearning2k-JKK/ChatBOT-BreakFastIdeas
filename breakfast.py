import os
import sys
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI


def main() -> None:
  # Load variables from .env into the environment.
  load_dotenv()

  if not os.environ.get("OPENAI_API_KEY"):
    sys.exit("Error: OPENAI_API_KEY is not set in your .env file or environment.")

  # ChatOpenAI automatically reads OPENAI_API_KEY from the environment.
  # temperature=0.7 gives varied ideas across runs; set to 0 for near-identical outputs.
  llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.7)

  prompt = (
      "Give me exactly 5 healthy breakfast ideas. "
      "Format rules: numbered list (1. through 5.), one line per idea, "
      "no preamble, no intro, and no closing remarks."
  )

  # invoke() returns an AIMessage object, not a plain string.
  response = llm.invoke(prompt)

  # Extract and print only the text content.
  print(response.content)


if __name__ == "__main__":
  main()