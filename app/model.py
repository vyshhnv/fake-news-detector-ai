from transformers import pipeline


def load_model():
    """
    Load Microsoft ProphetNet fake news model
    (High accuracy, heavy model)
    """

    model_name = "vikram71198/distilroberta-base-finetuned-fake-news-detection"

    return pipeline(
        "text-classification",
        model=model_name,
        tokenizer=model_name
    )