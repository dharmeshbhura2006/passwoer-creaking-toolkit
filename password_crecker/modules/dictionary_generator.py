import re
from typing import List, Optional


def generate_candidates(name: str, birth_year: Optional[int] = None, nickname: Optional[str] = None, favorite_number: Optional[int] = None) -> List[str]:
    if not name:
        return []

    base_names = [name.lower(), name.title(), name.upper()]
    if nickname:
        base_names.extend([nickname.lower(), nickname.title(), nickname.upper()])

    candidates = set()
    for base in base_names:
        candidates.add(base)
        if birth_year:
            candidates.add(f"{base}{birth_year}")
            candidates.add(f"{base}{birth_year}!")
        if favorite_number is not None:
            candidates.add(f"{base}{favorite_number}")
            candidates.add(f"{base}@{favorite_number}")
        if birth_year and favorite_number is not None:
            candidates.add(f"{base}{birth_year}{favorite_number}")
            candidates.add(f"{base}#{birth_year}")

        if len(base) >= 3:
            simple = base.lower()
            candidates.add(simple.replace("a", "@"))
            candidates.add(simple.replace("i", "1"))
            candidates.add(simple.replace("o", "0"))
            candidates.add(simple.replace("s", "$"))
            candidates.add(simple.replace("t", "7"))

    if nickname:
        nickname_forms = [nickname.lower(), nickname.title(), nickname.upper()]
        for nickname_form in nickname_forms:
            candidates.add(f"{nickname_form}123")
            candidates.add(f"{nickname_form}@123")
            candidates.add(f"{nickname_form}01")

    # Keep only a manageable list of realistic test candidates
    ordered = []
    for candidate in sorted(candidates):
        if len(candidate) <= 20 and re.search(r"[a-zA-Z]", candidate):
            ordered.append(candidate)
    return ordered[:80]
