from ollama_client import ask_codellama

def build_prompt(code, source_lang, target_lang, optimization="standard", include_comments=True):
    base_prompt = f"""
You are an expert code converter.

Task: Convert the following code from {source_lang} to {target_lang}.
"""
    
    # Add optimization-specific instructions
    if optimization == "standard":
        optimization_instructions = """
CONVERSION STYLE: Standard Conversion
- Maintain the original logic and structure
- Use idiomatic patterns for the target language
- Keep the same level of abstraction
- Preserve the original algorithm approach
"""
    elif optimization == "optimized":
        optimization_instructions = """
CONVERSION STYLE: Performance Optimized
- Optimize for speed and efficiency
- Use the most performant data structures and algorithms
- Minimize memory allocations and copies
- Leverage language-specific optimizations
- Consider time complexity improvements
- Use built-in optimized functions where available
"""
    elif optimization == "readable":
        optimization_instructions = """
CONVERSION STYLE: Readability Focused
- Prioritize code clarity and maintainability
- Use descriptive variable and function names
- Add explanatory comments for complex logic
- Break down complex operations into smaller, clear steps
- Use consistent formatting and spacing
- Make the code self-documenting
"""
    elif optimization == "compact":
        optimization_instructions = """
CONVERSION STYLE: Compact Code
- Minimize code length while maintaining functionality
- Use concise syntax and expressions
- Combine operations where appropriate
- Use language-specific shortcuts and idioms
- Reduce unnecessary variables and intermediate steps
- Aim for the shortest possible implementation
"""
    else:
        optimization_instructions = """
CONVERSION STYLE: Standard Conversion
- Maintain the original logic and structure
- Use idiomatic patterns for the target language
"""
    
    # Add comment handling instructions
    comment_instructions = """
- Include explanatory comments to make the code more understandable
- Add comments for complex logic, algorithms, and important steps
- Use clear, concise comments that explain the "why" not just the "what"
""" if include_comments else """
- DO NOT add comments unless they are present in the original code
- Keep the code minimal without explanatory text
"""
    
    prompt = f"""{base_prompt}
{optimization_instructions}
{comment_instructions}

STRICT RULES:
- Output ONLY the converted code. DO NOT add any explanation, heading, or extra text.
- DO NOT use code fences (no ``` or ~~~ or similar markdown anywhere).
- DO NOT mention the source or target language in the output.
- Include ALL required imports/includes for the code to run.
- The output must be ready-to-run code in {target_lang}.
- DO NOT add file names, labels, or any extra lines.
- DO NOT prepend or append any text.
- If the original code is incomplete, make a best effort to complete it in the target language.

Code to convert:
{code}
"""
    return prompt

def postprocess_converted_code(output):
    # Remove code fences and leading explanations
    lines = output.splitlines()
    # Remove lines that are just code fences or empty
    lines = [line for line in lines if not line.strip().startswith('```') and not line.strip().startswith('~~~')]
    # Remove leading lines that are not code (stop at first likely code line)
    code_start = 0
    for i, line in enumerate(lines):
        l = line.strip()
        if l.startswith('#') or l.startswith('import') or l.startswith('def') or l.startswith('class') or l.startswith('public') or l.startswith('using') or l.startswith('package') or l.startswith('function') or l.startswith('var') or l.startswith('let') or l.startswith('const') or l.startswith('int') or l.startswith('std::') or l.startswith('main') or l.startswith('include') or l.startswith('<'):
            code_start = i
            break
    code_lines = lines[code_start:]
    return '\n'.join(code_lines).strip()

def convert_code(code, source_lang, target_lang, optimization="standard", include_comments=True):
    prompt = build_prompt(code, source_lang, target_lang, optimization, include_comments)
    result = ask_codellama(prompt)
    return postprocess_converted_code(result)