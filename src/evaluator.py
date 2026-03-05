import os
import json
import re
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

class LLMEvaluator:
    def __init__(self, judge_model: str = "gpt-4o"):
        self.llm = ChatOpenAI(model=judge_model, temperature=0, model_kwargs={"response_format": {"type": "json_object"}})

    def evaluate_comparison(self, prompt_text: str, response_a: str, response_b: str, model_a: str, model_b: str):
        template = """
        You are a professional AI Evaluator and Quality Auditor.
        Your task is to compare two AI responses and determine which one is better based on:
        1. Factuality
        2. Helpfulness
        3. Logical Chain-of-Thought (Reasoning)
        4. Instruction Following

        Prompt:
        {prompt}

        Response A (from {model_a}):
        {response_a}

        Response B (from {model_b}):
        {response_b}

        Provide your evaluation in the following JSON format:
        {{
            "winner": "Model A" | "Model B" | "Tie",
            "score_a": 0-10,
            "score_b": 0-10,
            "rationale": "Detailed explanation of why the winner was chosen, highlighting specific errors or superior logic."
        }}
        """

        prompt_tpl = ChatPromptTemplate.from_template(template)
        chain = prompt_tpl | self.llm

        result = chain.invoke({
            "prompt": prompt_text,
            "response_a": response_a,
            "response_b": response_b,
            "model_a": model_a,
            "model_b": model_b
        })

        content = result.content.strip()
        # Strip markdown code fences if present (e.g. ```json ... ``` or ``` ... ```)
        content = re.sub(r'^```[a-z]*\n?', '', content)
        content = re.sub(r'\n?```$', '', content)

        try:
            return json.loads(content.strip())
        except json.JSONDecodeError as e:
            return {
                "winner": "Error",
                "score_a": 0,
                "score_b": 0,
                "rationale": f"Evaluator returned invalid JSON: {e}. Raw response: {content[:200]}"
            }

if __name__ == "__main__":
    evaluator = LLMEvaluator()
    # rationale = evaluator.evaluate_comparison(...)
