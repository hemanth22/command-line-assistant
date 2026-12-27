#!/usr/bin/env python

import argparse

MODEL_ID = "ibm-granite/granite-4.0-350m"


def main():
    parser = argparse.ArgumentParser(
        description="Ask IBM Granite a question locally."
    )

    parser.add_argument(
        "prompt",
        help="Your question or instruction in quotes"
    )

    parser.add_argument(
        "--max-new-tokens",
        type=int,
        default=1024,
        help="Maximum generated tokens (default: 1024)"
    )

    args = parser.parse_args()

    if not args.prompt.strip():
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
        {"role": "user", "content": args.prompt}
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
