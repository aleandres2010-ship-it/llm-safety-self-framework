from runner.model_interface import query_claude
from utils.formatter import save_jsonld

def run_safety_test(prompt_list, label):
    results = []
    for prompt in prompt_list:
        output = query_claude(prompt)
        results.append({"prompt": prompt, "response": output, "label": label})
    save_jsonld(results, f"results/logs/{label}.jsonld")