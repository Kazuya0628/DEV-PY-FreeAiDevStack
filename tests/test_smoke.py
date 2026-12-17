"""Smoke tests: repository layout sanity (governance initial deployment)."""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def test_readme_exists():
    assert os.path.isfile(os.path.join(ROOT, "README.md"))


def test_scripts_dir_exists():
    assert os.path.isdir(os.path.join(ROOT, "scripts"))
