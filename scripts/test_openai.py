
from openai import OpenAI

print("=" * 45)
print("OPENAI SDK VERIFICATION")
print("=" * 45)

try:
    client = OpenAI(api_key="test-key")

    print("OpenAI SDK: SUCCESS")
    print("Client Initialization: SUCCESS")

except Exception as error:
    print("ERROR:", error)

print("=" * 45)
