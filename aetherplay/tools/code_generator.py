"""Code Generator – template-based code generation for multiple languages."""

TEMPLATES = {
    "Python": {
        "function": '''def {name}({params}):
    """{description}"""
    {body}
    return result
''',
        "class": '''class {name}:
    """{description}"""

    def __init__(self{init_params}):
        {init_body}

    def __repr__(self):
        return f"{name}({{self.__dict__}})"
''',
        "api": '''from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="{name}")

class ItemRequest(BaseModel):
    {fields}

@app.get("/")
async def root():
    return {{"message": "Welcome to {name}"}}

@app.post("/items")
async def create_item(item: ItemRequest):
    return {{"status": "created", "item": item.dict()}}

@app.get("/items/{{item_id}}")
async def get_item(item_id: int):
    return {{"item_id": item_id}}
''',
    },
    "JavaScript": {
        "function": '''/**
 * {description}
 */
function {name}({params}) {{
    {body}
    return result;
}}

module.exports = {{ {name} }};
''',
        "class": '''/**
 * {description}
 */
class {name} {{
    constructor({params}) {{
        {init_body}
    }}

    toString() {{
        return `{name}(${{JSON.stringify(this)}})`;
    }}
}}

module.exports = {name};
''',
    },
    "TypeScript": {
        "function": '''/**
 * {description}
 */
export function {name}({params}): {return_type} {{
    {body}
    return result;
}}
''',
        "class": '''/**
 * {description}
 */
export class {name} {{
    {fields}

    constructor({params}) {{
        {init_body}
    }}
}}
''',
    },
    "SQL": {
        "table": '''-- {description}
CREATE TABLE IF NOT EXISTS {name} (
    id SERIAL PRIMARY KEY,
    {columns}
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Index for common queries
CREATE INDEX idx_{name}_created ON {name}(created_at);
''',
        "query": '''-- {description}
SELECT
    {columns}
FROM {table}
WHERE {conditions}
ORDER BY {order}
LIMIT {limit};
''',
    },
    "Bash": {
        "script": '''#!/bin/bash
# {description}
set -euo pipefail

LOG_FILE="/var/log/{name}.log"

log() {{
    echo "[$(date '+%Y-%m-%d %H:%M:%S')] $1" | tee -a "$LOG_FILE"
}}

main() {{
    log "Starting {name}..."
    {body}
    log "Done."
}}

main "$@"
''',
    },
    "Rust": {
        "function": '''/// {description}
fn {name}({params}) -> {return_type} {{
    {body}
}}

#[cfg(test)]
mod tests {{
    use super::*;

    #[test]
    fn test_{name}() {{
        // TODO: Add test
        assert!(true);
    }}
}}
''',
    },
    "Go": {
        "function": '''package main

import "fmt"

// {name} - {description}
func {name}({params}) {return_type} {{
    {body}
    return result
}}

func main() {{
    result := {name}()
    fmt.Println(result)
}}
''',
    },
}


def _detect_intent(prompt: str) -> tuple[str, dict]:
    """Detect what kind of code the user wants."""
    prompt_lower = prompt.lower()
    context = {"name": "myFunction", "description": prompt, "params": "", "body": "    # TODO: Implement",
               "init_params": "", "init_body": "pass", "fields": "name: str", "columns": "name VARCHAR(255)",
               "table": "items", "conditions": "1=1", "order": "id", "limit": "100",
               "return_type": "str", "init_body": "pass"}

    # Extract name hints
    import re
    name_match = re.search(r'(?:called?|named?|for)\s+["\']?(\w+)', prompt_lower)
    if name_match:
        context["name"] = name_match.group(1)

    if any(w in prompt_lower for w in ["class", "object", "model", "entity"]):
        return "class", context
    elif any(w in prompt_lower for w in ["api", "endpoint", "rest", "server"]):
        return "api", context
    elif any(w in prompt_lower for w in ["table", "database", "schema"]):
        return "table", context
    elif any(w in prompt_lower for w in ["script", "bash", "shell"]):
        return "script", context
    elif any(w in prompt_lower for w in ["query", "select", "sql"]):
        return "query", context
    else:
        return "function", context


def generate_code(prompt: str, language: str = "Python") -> str:
    """Generate code based on prompt and language selection."""
    if not prompt or not prompt.strip():
        return "# Please describe what code you need."

    intent, context = _detect_intent(prompt)

    lang_templates = TEMPLATES.get(language, TEMPLATES["Python"])
    template_key = intent if intent in lang_templates else list(lang_templates.keys())[0]
    template = lang_templates[template_key]

    try:
        code = template.format(**context)
    except KeyError:
        code = template.format_map({k: context.get(k, "TODO") for k in
                                     ["name", "description", "params", "body", "init_params",
                                      "init_body", "fields", "columns", "table", "conditions",
                                      "order", "limit", "return_type"]})

    header = f"# Generated by AetherPlay 🌌\n# Prompt: {prompt}\n# Language: {language}\n\n"
    return header + code
