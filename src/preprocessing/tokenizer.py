from transformers import AutoTokenizer

MODEL_NAME = "google/pegasus-xsum"

def load_pegasus_tokenizer():
    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
    return tokenizer


def tokenize_dataset(
    examples,
    tokenizer,
    max_input_length=1024,
    max_target_length=256
):
    inputs = tokenizer(
        examples["article"],
        max_length=max_input_length,
        truncation=True
    )

    targets = tokenizer(
        text_target=examples["abstract"],
        max_length=max_target_length,
        truncation=True
    )

    inputs["labels"] = targets["input_ids"]

    return inputs