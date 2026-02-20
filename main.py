import asyncio
import os
import yaml
from src.benchmarker import LLMBenchmarker
from src.evaluator import LLMEvaluator

async def main():
    print("🚀 Starting Code Rationale Labs Pipeline...")
    
    # 1. Setup Models
    # Using two OpenAI models because Anthropic is currently empty
    models_to_test = [
        {"provider": "openai", "name": "gpt-4o"},
        {"provider": "openai", "name": "gpt-4o-mini"}
    ]
    
    # 2. Run Benchmarks
    benchmarker = LLMBenchmarker(models_to_test)
    results = await benchmarker.run_all('data/prompts.yaml')
    benchmarker.save_results('data/results.json')
    
    # 3. Evaluate Results (Model A vs Model B)
    print("\n⚖️ Evaluating responses...")
    evaluator = LLMEvaluator()
    
    # Group results by prompt_id
    grouped = {}
    for res in results:
        pid = res['prompt_id']
        if pid not in grouped: grouped[pid] = {}
        grouped[pid][res['model']] = res['response']

    final_report = []
    
    # Load prompts to get the text
    with open('data/prompts.yaml', 'r') as f:
        prompts = yaml.safe_load(f)['benchmarks']
        prompt_map = {p['id']: p['prompt'] for p in prompts}

    for pid, res_map in grouped.items():
        if len(res_map) >= 2:
            model_names = list(res_map.keys())
            model_a, model_b = model_names[0], model_names[1]
            
            evaluation = evaluator.evaluate_comparison(
                prompt_text=prompt_map[pid],
                response_a=res_map[model_a],
                response_b=res_map[model_b],
                model_a=model_a,
                model_b=model_b
            )
            
            final_report.append({
                "prompt_id": pid,
                "model_a": model_a,
                "model_b": model_b,
                "responses": res_map,
                "evaluation": evaluation
            })

    with open('data/final_report.json', 'w') as f:
        import json
        json.dump(final_report, f, indent=2)
    
    print("\n✅ Pipeline complete. Final report saved to data/final_report.json")

if __name__ == "__main__":
    asyncio.run(main())
