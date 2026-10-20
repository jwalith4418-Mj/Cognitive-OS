#!/usr/bin/env python3
"""
Cognitive OS — External Benchmark Runner
Runs HumanEval evaluation locally (no API key for harness).
Requires API key for model inference.

Usage:
  python benchmark-runner.py --bench humaneval --n 20
  python benchmark-runner.py --bench mmlu
  python benchmark-runner.py --bench all
"""

import argparse, json, subprocess, tempfile, os, re, sys, datetime
from pathlib import Path

REPO_ROOT = Path(__file__).parent.parent.parent

def load_skill():
    return (REPO_ROOT / "SKILL.md").read_text()

def call_model(prompt, system_prompt, model="claude-sonnet-4-20250514"):
    """Call Anthropic API. Requires ANTHROPIC_API_KEY env var."""
    try:
        import anthropic
        client = anthropic.Anthropic()
        r = client.messages.create(
            model=model, max_tokens=600,
            system=system_prompt,
            messages=[{"role": "user", "content": prompt}]
        )
        return r.content[0].text
    except ImportError:
        sys.exit("pip install anthropic")
    except Exception as e:
        sys.exit(f"API error: {e}")

def run_python(code):
    with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False) as f:
        f.write(code); fname = f.name
    try:
        r = subprocess.run(['python3', fname], capture_output=True, timeout=10)
        os.unlink(fname)
        return r.returncode == 0, r.stderr.decode()[:200]
    except Exception as e:
        try: os.unlink(fname)
        except: pass
        return False, str(e)

def strip_fences(text):
    return re.sub(r'```(?:python)?\n?', '', text).replace('```', '').strip()

# ── HumanEval ─────────────────────────────────────────────────────────────────

def run_humaneval(n=10, skill=True):
    """
    Runs HumanEval pass@1 evaluation.
    Downloads problems from: github.com/openai/human-eval
    """
    import gzip, urllib.request
    print(f"Downloading HumanEval dataset...")
    url = "https://github.com/openai/human-eval/raw/master/data/HumanEval.jsonl.gz"
    req = urllib.request.Request(url, headers={"User-Agent": "curl/7.0"})
    with urllib.request.urlopen(req, timeout=30) as r:
        problems = [json.loads(l) for l in gzip.decompress(r.read()).decode().strip().split('\n')]
    
    problems = problems[:n]
    skill_text = load_skill() if skill else ""
    sys_prompt = (f"You are an expert Python programmer.\n{skill_text}" if skill
                  else "You are an expert Python programmer. Return only the function implementation.")
    
    results = []
    for p in problems:
        prompt = f"Complete this Python function. Return ONLY the implementation body:\n\n{p['prompt']}"
        response = call_model(prompt, sys_prompt)
        impl = strip_fences(response)
        full_code = p['prompt'] + "\n" + impl + "\n\n" + p['test'] + f"\n\ncheck({p['entry_point']})\n"
        passed, err = run_python(full_code)
        results.append({"task_id": p['task_id'], "pass": passed, "err": err if not passed else ""})
        print(f"  {p['task_id']}: {'PASS' if passed else 'FAIL'}")
    
    rate = sum(r['pass'] for r in results) / len(results)
    print(f"\nHumanEval pass@1: {sum(r['pass'] for r in results)}/{len(results)} = {rate:.0%}")
    return {"benchmark": "humaneval", "n": n, "skill": skill,
            "passed": sum(r['pass'] for r in results), "total": len(results),
            "pass_at_1": rate, "results": results}

# ── MMLU ──────────────────────────────────────────────────────────────────────

def run_mmlu(skill=True):
    """Runs MMLU on the embedded sample (mmlu_sample.json)."""
    sample_path = Path(__file__).parent / "mmlu_sample.json"
    questions = json.loads(sample_path.read_text())
    
    skill_text = load_skill() if skill else ""
    sys_prompt = (f"You are a knowledgeable assistant.\n{skill_text}" if skill
                  else "Answer this multiple-choice question. State only the letter (A/B/C/D).")
    
    results = []
    for q in questions:
        choices = "\n".join(f"{chr(65+i)}) {c}" for i, c in enumerate(q['choices']))
        prompt = f"{q['question']}\n\n{choices}\n\nAnswer:"
        response = call_model(prompt, sys_prompt)
        
        correct = q['answer']
        patterns = [r'(?:answer is?|correct[:\s]+)\s*([A-D])\b',
                    r'\*\*([A-D])\*\*', r'^([A-D])[.)]', r'\b([A-D])\b']
        chosen = None
        for pat in patterns:
            m = re.search(pat, response, re.I|re.M)
            if m: chosen = m.group(1).upper(); break
        if not chosen:
            counts = {l: response.upper().count(l) for l in 'ABCD'}
            chosen = max(counts, key=counts.get)
        
        ok = chosen == correct
        results.append({"subject": q['subject'], "pass": ok,
                        "correct": correct, "chosen": chosen})
        print(f"  {q['subject'][:30]}: {chosen} ({'✓' if ok else '✗'})")
    
    acc = sum(r['pass'] for r in results) / len(results)
    print(f"\nMMLU accuracy: {sum(r['pass'] for r in results)}/{len(results)} = {acc:.0%}")
    return {"benchmark": "mmlu", "skill": skill, "accuracy": acc, "results": results}

# ── Main ──────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--bench", choices=["humaneval", "mmlu", "all"], default="humaneval")
    parser.add_argument("--n", type=int, default=10, help="HumanEval problems to run")
    parser.add_argument("--no-skill", action="store_true", help="Run without Cognitive OS")
    args = parser.parse_args()

    use_skill = not args.no_skill
    print(f"Mode: {'Cognitive OS' if use_skill else 'Baseline (no skill)'}\n")

    all_results = {}
    ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")

    if args.bench in ("humaneval", "all"):
        all_results["humaneval"] = run_humaneval(n=args.n, skill=use_skill)
    if args.bench in ("mmlu", "all"):
        all_results["mmlu"] = run_mmlu(skill=use_skill)

    out = Path(__file__).parent / f"run_{ts}.json"
    out.write_text(json.dumps({"timestamp": ts, "skill": use_skill,
                                "results": all_results}, indent=2))
    print(f"\nSaved → {out}")
