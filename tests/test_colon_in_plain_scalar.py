"""
Tests for ':' inside plain scalars (YAML 1.2.2, section 7.3.3).

A ':' belongs to a plain scalar only when a "safe" character follows it, and that
following character may itself be the ':' value indicator.
"""

import pytest

import yaml


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        # A key ending in a colon
        ("hr:: 65", {"hr:": 65}),
        ("x: 1\nhr:: 65\n", {"x": 1, "hr:": 65}),
        ("a::: 1", {"a::": 1}),
        ("- a:: 1\n", [{"a:": 1}]),
        ("a::\n  b: 1\n", {"a:": {"b": 1}}),
        ("{avg:: 1, b: 2}", {"avg:": 1, "b": 2}),
        ("[a:: 1]", [{"a:": 1}]),
        ("[a::]", [{"a:": None}]),
    ],
)
def test_key_ending_in_colon(text, expected):
    assert yaml.safe_load(text) == expected


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("a:b", "a:b"),
        ("std::vector: 1", {"std::vector": 1}),
        ("x: std::vector", {"x": "std::vector"}),
        ("k: ::1", {"k": "::1"}),
        ("url: http://x.y/z", {"url": "http://x.y/z"}),
        ("a:#b: 1", {"a:#b": 1}),
        ("a: x\n  ::y\n", {"a": "x ::y"}),
        ("{url: http://x}", {"url": "http://x"}),
    ],
)
def test_colon_inside_plain_scalar(text, expected):
    assert yaml.safe_load(text) == expected
