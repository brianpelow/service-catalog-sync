"""Inference does not guess."""

from __future__ import annotations

from pathlib import Path

import pytest

from catalogsync.scanners.repo import scan_repo


def test_package_json_alone_is_javascript(tmp_path: Path) -> None:
    (tmp_path / "package.json").write_text("{}")
    assert scan_repo(tmp_path).language == "JavaScript"


@pytest.mark.parametrize(
    ("readme", "expected"),
    [
        ("# x\nSorts the alphabet. Replaces archived logs.\n", "production"),
        ("# x\nThis project is deprecated.\n", "deprecated"),
        ("# x\n**Status:** alpha\n", "experimental"),
    ],
)
def test_lifecycle(tmp_path: Path, readme: str, expected: str) -> None:
    (tmp_path / "README.md").write_text(readme)
    assert scan_repo(tmp_path).lifecycle == expected


def test_slug_comes_from_the_remote(tmp_path: Path) -> None:
    assert scan_repo(tmp_path).github_slug == ""
    (tmp_path / ".git").mkdir()
    (tmp_path / ".git" / "config").write_text(
        '[remote "origin"]\n\turl = git@github.com:acme/pay.git\n'
    )
    assert scan_repo(tmp_path).github_slug == "acme/pay"
