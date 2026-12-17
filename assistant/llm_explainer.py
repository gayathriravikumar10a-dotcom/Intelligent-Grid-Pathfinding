
import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()


def explain_benchmark(results):

    api_key = os.getenv("GROQ_API_KEY")

    if not api_key:
        raise ValueError(
            "GROQ_API_KEY is missing. Configure it in your .env file."
        )

    client = OpenAI(
        api_key=api_key,
        base_url="https://api.groq.com/openai/v1",
        timeout=45.0,
        max_retries=1
    )

    benchmark_data = results.to_string(index=False)

    prompt = f"""
You are a senior Artificial Intelligence engineer
specializing in classical search algorithms.

Analyze the following actual benchmark results:

{benchmark_data}

Prepare a technical report with these sections:

1. Executive Summary
2. BFS Performance Analysis
3. DFS Performance Analysis
4. A* Performance Analysis
5. Execution Time Comparison
6. Nodes Expanded Comparison
7. Path Length Comparison
8. Memory Consumption Analysis
9. Why A* Uses the Manhattan Heuristic
10. Final Technical Conclusion

Technical requirements:

- Use only the provided benchmark values for numerical claims.
- Explain why BFS guarantees shortest paths on an unweighted grid.
- Explain why DFS does not guarantee shortest paths.
- Explain the A* formula f(n) = g(n) + h(n).
- Explain how Manhattan distance guides A*.
- Do not claim A* is always the fastest.
- Mention that execution time depends on hardware and grid structure.
- If an algorithm failed, clearly mention that.
- Use beginner-friendly technical language.
- Format the answer using Markdown.
"""

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are an expert AI search algorithm "
                    "researcher and technical analyst."
                )
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3,
        max_completion_tokens=1500
    )

    explanation = response.choices[0].message.content

    if not explanation or not explanation.strip():
        raise RuntimeError("Groq returned an empty explanation.")

    return explanation.strip()
