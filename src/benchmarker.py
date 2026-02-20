import asyncio
import yaml
import json
import os
from typing import List, Dict
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic
from langchain_core.messages import HumanMessage

load_dotenv()

class LLMBenchmarker:
    def __init__(self, models: List[Dict]):
        self.models = models
        self.results = []

    def _get_model(self, model_info: Dict):
        provider = model_info['provider']
        name = model_info['name']
        
        if provider == 'openai':
            return ChatOpenAI(model=name, temperature=0)
        elif provider == 'anthropic':
            return ChatAnthropic(model=name, temperature=0)
        else:
            raise ValueError(f"Unsupported provider: {provider}")

    async def run_single_benchmark(self, prompt_data: Dict, model_info: Dict):
        model = self._get_model(model_info)
        prompt_text = prompt_data['prompt']
        
        print(f"Running '{prompt_data['id']}' on {model_info['name']}...")
        
        try:
            response = await model.ainvoke([HumanMessage(content=prompt_text)])
            return {
                "prompt_id": prompt_data['id'],
                "category": prompt_data['category'],
                "model": model_info['name'],
                "response": response.content,
                "status": "success"
            }
        except Exception as e:
            return {
                "prompt_id": prompt_data['id'],
                "model": model_info['name'],
                "error": str(e),
                "status": "failed"
            }

    async def run_all(self, prompts_file: str):
        with open(prompts_file, 'r') as f:
            data = yaml.safe_load(f)
            prompts = data['benchmarks']

        tasks = []
        for prompt in prompts:
            for model_info in self.models:
                tasks.append(self.run_single_benchmark(prompt, model_info))

        self.results = await asyncio.gather(*tasks)
        return self.results

    def save_results(self, output_file: str):
        with open(output_file, 'w') as f:
            json.dump(self.results, f, indent=2)
        print(f"Results saved to {output_file}")

if __name__ == "__main__":
    # Example usage
    models_to_test = [
        {"provider": "openai", "name": "gpt-4o"},
        {"provider": "anthropic", "name": "claude-3-5-sonnet-20240620"}
    ]
    
    benchmarker = LLMBenchmarker(models_to_test)
    
    # In a real scenario, this would be run inside an async loop
    # asyncio.run(benchmarker.run_all('data/prompts.yaml'))
