#!/usr/bin/env python

import argparse
from pathlib import Path

MODEL_ID = "ibm-granite/granite-4.0-350m"


def main():
    parser = argparse.ArgumentParser(
        description="Ask IBM Granite a question locally."
    )

    # Accept either a command-line prompt or a file
    group = parser.add_mutually_exclusive_group(required=True)

    group.add_argument(
        "prompt",
        nargs="?",
        help="Your question or instruction in quotes"
    )

    group.add_argument(
        "-f",
        "--file",
        type=Path,
        help="Read the prompt from a text file"
    )

    parser.add_argument(
        "--max-new-tokens",
        type=int,
        default=1024,
        help="Maximum generated tokens (default: 1024)"
    )

    args = parser.parse_args()

    # Read prompt from file or command line
    if args.file:
        try:
            prompt = args.file.read_text(encoding="utf-8").strip()

        except FileNotFoundError:
            parser.error(f"File not found: {args.file}")

        except PermissionError:
            parser.error(f"Permission denied: {args.file}")

        except UnicodeDecodeError:
            parser.error("Input file must be UTF-8 encoded.")

        except OSError as error:
            parser.error(f"Error reading file: {error}")

    else:
        prompt = args.prompt.strip()

    # Validate input
    if not prompt:
        parser.error("The prompt cannot be empty.")

    if args.max_new_tokens < 1:
        parser.error("--max-new-tokens must be positive.")

    from transformers import AutoTokenizer, AutoModelForCausalLM

    tokenizer = AutoTokenizer.from_pretrained(MODEL_ID)

    model = AutoModelForCausalLM.from_pretrained(
        MODEL_ID,
        device_map="auto"
    )

    messages = [
        {"role": "user", "content": prompt}
    ]

    inputs = tokenizer.apply_chat_template(
        messages,
        add_generation_prompt=True,
        tokenize=True,
        return_dict=True,
        return_tensors="pt",
    ).to(model.device)

    outputs = model.generate(
        **inputs,
        max_new_tokens=args.max_new_tokens
    )

    prompt_length = inputs["input_ids"].shape[-1]

    response = tokenizer.decode(
        outputs[0][prompt_length:],
        skip_special_tokens=True
    )

    print(response)


if __name__ == "__main__":
    main()
