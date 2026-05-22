def create_letters(base_letter: str, names: list[str]) -> list[str]:
    return [base_letter.replace("[name]", name) for name in names if name.strip()]
