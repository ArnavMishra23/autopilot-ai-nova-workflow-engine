def validate_results(results):
    """
    Simulated multimodal validator.
    Later will use Nova multimodal embeddings.
    """

    validations = []

    for r in results:
        validations.append(f"Validated ✔ {r}")

    return validations