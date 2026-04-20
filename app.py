import pandas as pd
import ollama

# Load data
df = pd.read_csv("data.csv")

# Ask question
question = input("Ask your question: ")

# Send to AI
response = ollama.chat(
    model="Phi",
    messages=[
        {
            "role": "user",
            "content": f"""
            You are a data analyst.

            Dataset columns: {df.columns.tolist()}

            Write Python pandas code to answer:
            {question}

            Only return code. No explanation.
            """
        }
    ]
)

# Extract code
code = response['message']['content']

print("\nGenerated Code:\n", code)

# Execute code
print("\nResult:\n")
exec(code)