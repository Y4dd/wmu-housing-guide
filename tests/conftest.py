import os

# The Groq client is mocked in the tests, but the code still reads the key.
os.environ.setdefault("GROQ_API_KEY", "test")
