import argparse
import os
import sys
import subprocess
import shutil

try:
    import openai
except ImportError:
    openai = None

def run_cmd(cmd: list, cwd: str = None) -> str:
    try:
        result = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, check=True)
        return result.stdout.strip()
    except subprocess.CalledProcessError as e:
        print(f"Command failed: {' '.join(cmd)}")
        print(e.stderr)
        sys.exit(1)

def generate_code(feature: str) -> str:
    if not openai:
        return f"# OpenAI not installed. Mock implementation for: {feature}\nprint('Mock Feature Complete')"
        
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return f"# OPENAI_API_KEY not set. Mock implementation for: {feature}\nprint('Mock Feature Complete')"

    openai.api_key = api_key
    
    prompt = f"Write a complete Python script to implement this feature: {feature}. Output ONLY the raw Python code."
    try:
        completion = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are an expert Python developer."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=500
        )
        code = completion.choices[0].message.content.strip()
        if code.startswith("```python"): code = code[9:]
        if code.startswith("```"): code = code[3:]
        if code.endswith("```"): code = code[:-3]
        return code.strip()
    except Exception as e:
        return f"# AI Error: {e}"

def generate_pr_description(feature: str, code: str) -> str:
    if not openai:
        return f"# Pull Request: Implementation of {feature}\n\n*Auto-generated mock PR description*"
        
    prompt = f"""Generate a professional GitHub Pull Request description in Markdown for the following feature.
Feature Request: {feature}

Implemented Code:
```python
{code}
```

Include:
1. A descriptive title (as an H1)
2. Summary of Changes
3. Testing steps
"""
    try:
        completion = openai.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a professional software engineer writing PR descriptions."},
                {"role": "user", "content": prompt}
            ],
            max_tokens=400
        )
        return completion.choices[0].message.content.strip()
    except Exception as e:
        return f"Error generating PR description: {e}"

def setup_mock_repo(repo_path: str):
    if os.path.exists(repo_path):
        shutil.rmtree(repo_path)
    os.makedirs(repo_path, exist_ok=True)
    
    run_cmd(["git", "init"], cwd=repo_path)
    
    # Create an initial commit so we can branch off it
    with open(os.path.join(repo_path, "README.md"), "w") as f:
        f.write("# Mock Repository\n")
    run_cmd(["git", "add", "README.md"], cwd=repo_path)
    run_cmd(["git", "commit", "-m", "Initial commit"], cwd=repo_path)

def main():
    parser = argparse.ArgumentParser(description="Agentic Git PR Creator")
    parser.add_argument("--feature", type=str, required=True, help="Description of the feature to implement")
    args = parser.parse_args()

    repo_dir = "mock_repo"
    print(f"[*] Setting up isolated git repository at ./{repo_dir}...")
    setup_mock_repo(repo_dir)

    print(f"[*] Analyzing feature request: '{args.feature}'")
    
    print("[*] Creating feature branch...")
    branch_name = "feature/auto-implementation"
    run_cmd(["git", "checkout", "-b", branch_name], cwd=repo_dir)
    
    print("[*] Generating Python code via LLM...")
    code = generate_code(args.feature)
    
    file_path = os.path.join(repo_dir, "feature.py")
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(code)
        
    print("[*] Committing code to feature branch...")
    run_cmd(["git", "add", "feature.py"], cwd=repo_dir)
    run_cmd(["git", "commit", "-m", f"Implement: {args.feature}"], cwd=repo_dir)
    
    print("[*] Generating PR Description...")
    pr_desc = generate_pr_description(args.feature, code)
    
    print("\n==================================================")
    print("               PULL REQUEST DRAFT")
    print("==================================================")
    print(pr_desc)
    print("\n[*] Agent workflow complete. Check the mock_repo/ folder to see the git history.")

if __name__ == "__main__":
    main()
