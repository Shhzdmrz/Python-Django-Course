import os
from dotenv import load_dotenv

load_dotenv()
key = os.environ["CUSTOM_API_KEY"]
print(key)