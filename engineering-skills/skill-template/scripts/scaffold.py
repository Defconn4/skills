#!/usr/bin/env python3
"""Create a new Agent Skill from a reviewed JSON brief without replacing existing work."""

import argparse
import json
import re
from pathlib import Path
from string import Template
from typing import Any

ENTRY = Path(__file__).resolve().parents[1] / "assets" / "skill.md.tmpl"


def text(value: Any, key: str, *, multiline: bool = False) -> str:
    """Read a required piece of Markdown.

    Args:
        value: Supplied JSON value.
        key: Field label for validation errors.
        multiline: Whether the field can contain line breaks.

    Returns:
        The trimmed input.

    Raises:
        ValueError: A required value is missing or unsuitable for its position.
    """
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{key} must be a non-empty string")
    if not multiline and len(value.splitlines()) > 1:
        raise ValueError(f"{key} must fit on one line")
    if "\x00" in value:
        raise ValueError(f"{key} contains a null character")
    return value.strip()


def slug(value: Any) -> str:
    """Validate an identifier before using it as a directory or filename.

    Args:
        value: Skill name or reference slug from the brief.

    Returns:
        A lowercase identifier safe for a single path component.

    Raises:
        ValueError: The value is outside the accepted skill naming convention.
    """
    if (
        not isinstance(value, str)
        or len(value) > 64
        or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", value)
    ):
        raise ValueError("Use 1–64 lowercase letters, digits and single internal hyphens")
    return value


def render(brief: dict[str, Any]) -> dict[str, str]:
    """Validate the full brief and render its Markdown before touching the destination.

    Args:
        brief: A skill brief parsed from JSON.

    Returns:
        File contents keyed by relative destination.

    Raises:
        TypeError: The optional references field is not an array.
        ValueError: A field is invalid or repeated.
        OSError: The entry template cannot be read.
    """
    required = {"name", "description", "title", "purpose", "steps", "finish"}
    if not isinstance(brief, dict) or not required <= brief.keys():
        raise ValueError("Supply name, description, title, purpose, steps and finish")
    if set(brief) - required - {"references"}:
        raise ValueError("Unknown field in brief. Check the example before generating")
    name = slug(brief["name"])
    description = text(brief["description"], "description")
    if len(description) > 1024 or any(symbol in description for symbol in "<>"):
        raise ValueError("Keep the description within 1024 characters without angle brackets")
    steps = brief["steps"]
    if not isinstance(steps, list) or not steps:
        raise ValueError("Supply at least one step")
    numbered = [f"{i}. {text(step, 'step')}" for i, step in enumerate(steps, 1)]
    refs = brief.get("references", [])
    if not isinstance(refs, list):
        raise TypeError("references must be an array")
    files = {}
    links = []
    for ref in refs:
        if not isinstance(ref, dict) or set(ref) != {"slug", "title", "when", "body"}:
            raise ValueError("Each reference needs slug, title, when and body")
        path = f"references/{slug(ref['slug'])}.md"
        if path in files:
            raise ValueError(f"Duplicate reference path {path}")
        title = text(ref["title"], "reference title")
        if "[" in title or "]" in title:
            raise ValueError("Use a plain reference title without brackets")
        condition = text(ref["when"], "when")
        body = text(ref["body"], "body", multiline=True)
        links.append(f"- {condition} → [{title}]({path})")
        files[path] = f"# {title}\n\n{body}\n"
    routes = ""
    if links:
        routes = "\n## Read only when the condition applies\n\n" + "\n".join(links) + "\n"
    template = Template(ENTRY.read_text(encoding="utf-8"))
    # Quoted YAML keeps punctuation and names such as "yes" from changing metadata types.
    files["SKILL.md"] = template.substitute(
        name=json.dumps(name),
        description=json.dumps(description, ensure_ascii=False),
        title=text(brief["title"], "title"),
        purpose=text(brief["purpose"], "purpose", multiline=True),
        steps="\n\n".join(numbered),
        routes=routes,
        finish=text(brief["finish"], "finish", multiline=True),
    )
    return files


def main() -> None:
    """Read the brief and create a fresh skill beneath the requested output directory.

    Raises:
        SystemExit: The command line, input or destination is invalid.
    """
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("brief", type=Path, help="Completed JSON brief")
    parser.add_argument("--out", type=Path, required=True, help="Parent for the new skill")
    args = parser.parse_args()
    try:
        brief = json.loads(args.brief.read_text(encoding="utf-8"))
        files = render(brief)
        target = args.out / brief["name"]
        # A skill may already have local edits. Create a new directory before any file writes.
        target.mkdir(parents=True, exist_ok=False)
        for path, content in files.items():
            location = target / path
            location.parent.mkdir(exist_ok=True)
            with location.open("x", encoding="utf-8") as output:
                output.write(content)
    except (TypeError, ValueError, OSError) as error:
        parser.error(str(error))
    print(target)


if __name__ == "__main__":
    main()
