from typing import Annotated, Literal

from pydantic import BaseModel, ConfigDict, StringConstraints

ShortText = Annotated[
    str, StringConstraints(strip_whitespace=True, min_length=1, max_length=100)
]
ProblemText = Annotated[
    str, StringConstraints(strip_whitespace=True, min_length=1, max_length=2000)
]


class ChangeRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)

    service: ShortText | None
    owner: ShortText | None
    priority: Literal["low", "medium", "high"] | None
    problem: ProblemText | None


def extract_baseline(text: str) -> ChangeRequest:
    # shortcut: labelled lines only, compare with an LLM on free prose in Week 1.
    fields = dict.fromkeys(ChangeRequest.model_fields)
    for line in text.splitlines():
        key, separator, value = line.partition(":")
        key = key.strip().lower()
        if separator and key in fields:
            if fields[key] is not None:
                raise ValueError("Duplicate field")
            fields[key] = value.strip().lower() if key == "priority" else value.strip()
    return ChangeRequest.model_validate(fields)
