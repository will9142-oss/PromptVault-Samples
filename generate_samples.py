import json
import os

def generate_github_samples(source_json, target_dir):
    if not os.path.exists(source_json):
        print(f"Error: {source_json} not found.")
        return

    os.makedirs(target_dir, exist_ok=True)

    with open(source_json, "r") as f:
        prompts = json.load(f)

    # Pick 10 prompts to make public
    for i in range(min(10, len(prompts))):
        p = prompts[i]
        # Sanitize category for filename (replace /, &, etc with _)
        safe_cat = "".join([c if c.isalnum() else "_" for c in p["category"]])
        filename = f"{safe_cat}_{i}.md"
        filepath = os.path.join(target_dir, filename)

        content = f"""# {p['title']}

**Category**: {p['category']}

## Description
{p['desc']}

---

## [PROMPT]

```text
{p['content']}
```

---

*Unlock 100+ premium prompts at [PromptVault.io](https://monetize-web.web.app)*
"""
        with open(filepath, "w") as out:
            out.write(content)
        print(f"✅ Generated: {filepath}")

if __name__ == "__main__":
    src = "projects/001_PromptVault/public/prompts_batch.json"
    target = "projects/001_PromptVault_GitHub/prompts"
    generate_github_samples(src, target)
