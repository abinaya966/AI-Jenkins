
import os
from google import genai

# Connect to Gemini AI
client = genai.Client(
    api_key=os.environ["GEMINI_API_KEY"]
)

# Read Jenkins build log
with open("jenkins.log", "r") as file:
    build_log = file.read()

# Analyze Jenkins log using Gemini
response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=f"""
    You are a DevOps Jenkins expert.

    Analyze the following Jenkins build log.

    Identify:
    1. Build status (SUCCESS or FAILURE)
    2. Errors found
    3. Root cause of failure
    4. Recommended solution

    Jenkins Build Log:
    {build_log}
    """
)

# Display analysis
print("\n===== GEMINI JENKINS ANALYZER =====\n")
print(response.text)
