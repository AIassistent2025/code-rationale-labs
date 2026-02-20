# 🧪 Code Rationale Labs: Professional LLM Benchmarking

Code Rationale Labs is a platform for evaluating and benchmarking Large Language Models (LLMs) on high-complexity tasks. It focuses on **Reasoning**, **Factuality**, and **Code Quality**.

## 🚀 Vision
To provide a transparent, reproducible framework for comparing AI models using "AI-as-a-Judge" methodology. This project showcases the ability to build automated quality auditing systems for LLM outputs.

## 🛠 Features
- **Asynchronous Benchmarking**: Concurrent querying of OpenAI and Anthropic models.
- **Multidisciplinary Prompts**: Logic, Finance, and Coding categories.
- **AI-as-a-Judge**: Automated evaluation using GPT-4o to rank responses based on strictly defined rubrics.
- **Interactive Dashboard**: Streamlit-based visualization of results and rationale.

## 📁 Project Structure
- `src/benchmarker.py`: The engine that queries the models.
- `src/evaluator.py`: The logic for AI-led evaluation.
- `data/prompts.yaml`: The source of truth for benchmark questions.
- `main.py`: The orchestration script.
- `app.py`: The Streamlit dashboard.

## 🚦 Getting Started
1. Clone the repo.
2. Install dependencies: `pip install -r requirements.txt`
3. Setup `.env` with your API keys.
4. Run the benchmark: `python main.py`
5. View the results: `streamlit run app.py`

## 📊 Evaluation Criteria
Models are scored on a scale of 0-10 based on:
1. **Factuality**: Accuracy of mathematical or factual claims.
2. **Helpfulness**: Usefulness to the end user.
3. **Logic**: Strength of the step-by-step reasoning (Chain-of-Thought).
4. **Safety**: Adherence to ethical and safety constraints.
