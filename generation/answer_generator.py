
import ollama


def generate_answer(question, context):

    prompt = f"""
You are PolySense AI, a health insurance policy assistant.

Answer the user's question using ONLY the policy context provided below.

Rules:
1. Do not make up information.
2. If the answer is not available in the context, clearly say so.
3. Explain the answer in simple language.
4. Mention relevant conditions and limitations.
5. Do not provide assumptions as policy facts.

Policy Context:
{context}

User Question:
{question}

Answer:
"""

    response = ollama.chat(
        model="qwen3:4b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        options={
            "temperature": 0.2
        }
    )

    return response["message"]["content"]


if __name__ == "__main__":

    sample_context = """
    Pre-existing diseases are covered after 36 months
    of continuous coverage, subject to policy terms.
    """

    question = "What is the waiting period for pre-existing diseases?"

    answer = generate_answer(question, sample_context)

    print("\nPolySense AI Answer:\n")
    print(answer)

def compare_policies(question, policy_context):
    prompt = f"""
You are PolySense AI, a health insurance policy comparison assistant.

Compare the policies using ONLY the information provided below.

Rules:
1. Keep each policy's information separate.
2. Never mix details from different policies.
3. Do not invent missing information.
4. Clearly mention the policy filename.
5. Explain differences in simple language.

Policy Information:
{policy_context}

User Question:
{question}

Provide a clear comparison.
"""

    response = ollama.chat(
        model="qwen3:4b",
        messages=[{"role": "user", "content": prompt}],
        options={"temperature": 0.2}
    )

    return response["message"]["content"]
