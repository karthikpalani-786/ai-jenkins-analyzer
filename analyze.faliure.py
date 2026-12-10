import os
import sys
import json
import urllib.request
import urllib.error

# Step 1: Read Jenkins error log
log_file = "build.log"

with open(log_file, "r") as file:
    error_log = file.read()

print("\n================================")
print("AI BUILD FAILURE ANALYZER")
print("================================")

# Step 2: Prepare prompt for AI
prompt = f"""
You are an experienced DevOps engineer.

Analyze the following Jenkins build failure.

ERROR LOG:
{error_log}

Provide your analysis in this format:

1. Error identification
2. Root cause
3. Why the build failed
4. Recommended solution
5. Corrected code example if applicable

Keep the explanation simple.
"""

# Step 3: Get API key from Jenkins credentials
api_key = os.environ.get("Gemini API Key")

if not api_key:
    print("ERROR: Gemini API key is missing.")
    sys.exit(1)

# Step 4: Prepare Gemini API request
url = (
    "https://generativelanguage.googleapis.com/"
    "v1beta/models/gemini-2.5-flash:generateContent"
)

payload = {
    "contents": [
        {
            "parts": [
                {"text": prompt}
            ]
        }
    ]
}

data = json.dumps(payload).encode("utf-8")

request = urllib.request.Request(
    url,
    data=data,
    headers={
        "Content-Type": "application/json",
        "x-goog-api-key": api_key
    },
    method="POST"
)

# Step 5: Send error logs to AI
try:
    with urllib.request.urlopen(request, timeout=45) as response:
        result = json.loads(response.read().decode("utf-8"))

    # Step 6: Display AI response
    analysis = result["candidates"][0]["content"]["parts"][0]["text"]

    print("\nAI GENERATED ANALYSIS")
    print("============================")
    print(analysis)

except (urllib.error.URLError, KeyError, IndexError, ValueError) as error:
    print("AI analysis could not be completed:", str(error))
    sys.exit(1)



