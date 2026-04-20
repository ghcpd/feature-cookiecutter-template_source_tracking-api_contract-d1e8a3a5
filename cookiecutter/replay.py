"""
cookiecutter.replay.

-------------------
"""

from __future__ import annotations

import json
import os
from typing import TYPE_CHECKING, Any

from cookiecutter.utils import make_sure_path_exists

if TYPE_CHECKING:
    from pathlib import Path


_TRANSIENT_REPLAY_KEYS = frozenset({'_source_type'})


def _normalize_context(context: dict[str, Any]) -> dict[str, Any]:
    """Keep replay data backward-compatible by stripping transient metadata."""
    if 'cookiecutter' not in context:
        msg = 'Context is required to contain a cookiecutter key'
        raise ValueError(msg)

    cookiecutter_context = context['cookiecutter']
    normalized_context = context.copy()
    normalized_context['cookiecutter'] = {
        key: value
        for key, value in cookiecutter_context.items()
        if key not in _TRANSIENT_REPLAY_KEYS
    }
    return normalized_context


def get_file_name(replay_dir: Path | str, template_name: str) -> str:
    """Get the name of file."""
    suffix = '.json' if not template_name.endswith('.json') else ''
    file_name = f'{template_name}{suffix}'
    return os.path.join(replay_dir, file_name)


def dump(replay_dir: Path | str, template_name: str, context: dict[str, Any]) -> None:
    """Write json data to file."""
    make_sure_path_exists(replay_dir)
    normalized_context = _normalize_context(context)

    replay_file = get_file_name(replay_dir, template_name)

    with open(replay_file, 'w', encoding="utf-8") as outfile:
        json.dump(normalized_context, outfile, indent=2)


def load(replay_dir: Path | str, template_name: str) -> dict[str, Any]:
    """Read json data from file."""
    replay_file = get_file_name(replay_dir, template_name)

    with open(replay_file, encoding="utf-8") as infile:
        context: dict[str, Any] = json.load(infile)
    return _normalize_context(context)
