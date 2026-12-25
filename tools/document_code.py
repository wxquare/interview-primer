"""Extract independently named examples from business and system design documents."""

from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[1]
EXAMPLE_DOCUMENTS = (
    ROOT / "algorithms/09-业务实现与工程工具.md",
    ROOT / "system-design/02-通用系统设计.md",
)


def code_examples():
    pattern = r"<!-- implementation: ([^\n]+) -->\s*```(\w+)\n(.*?)\n```"
    matches = [
        match
        for path in EXAMPLE_DOCUMENTS
        for match in re.findall(pattern, path.read_text(encoding="utf-8"), re.S)
    ]
    examples = {}
    for filename, language, source in matches:
        if filename in examples:
            raise ValueError(f"Duplicate example: {filename}")
        examples[filename] = (language, source + "\n")
    return examples


def example_source(filename, *, expand_includes=False):
    examples = code_examples()

    def extract(name, ancestors):
        if name in ancestors:
            raise ValueError(f"Cyclic example include: {name}")
        source = examples[name][1]
        if expand_includes:
            source = re.sub(
                r'^#include "([^"]+)"\s*$',
                lambda match: extract(match[1], ancestors | {name}),
                source,
                flags=re.M,
            )
            source = re.sub(r"^#pragma once\n", "", source, flags=re.M)
        return source

    return extract(filename, set())
