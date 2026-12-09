from __future__ import annotations
import copy
import pytest
from labelme._config._shape_color import validate_shape_color


@pytest.mark.parametrize(
    "config",
    [
        {},
        {"auto": None},
        {"uniform": None},
        {"by_label": None},
        {"auto": {"shift": -1}},
        {"uniform": {"color": [0, 255, 0]}},
        {"by_label": {"colors": None}},
    ],
    ids=[
        "empty",
        "auto-none",
        "uniform-none",
        "by-label-none",
        "negative-shift",
        "valid-uniform-rgb",
        "colors-none",
    ],
)
def test_validate_shape_color_accepts_valid_and_null_sections(
    *, config: dict[str, object]
) -> None:
    snapshot = copy.deepcopy(config)
    validate_shape_color(config=config)
    assert config == snapshot


@pytest.mark.parametrize(
    ("config", "message"),
    [
        ("not-a-dict", "shape_color must be a mapping"),
        ({"auto": False}, "shape_color.auto must be a mapping"),
        ({"uniform": []}, "shape_color.uniform must be a mapping"),
        ({"by_label": ""}, "shape_color.by_label must be a mapping"),
        ({"auto": {"shift": True}}, "shape_color.auto.shift must be an integer"),
        (
            {"by_label": {"colors": {"": [0, 0, 0]}}},
            "shape_color.by_label.colors keys must be non-empty strings",
        ),
        (
            {"mode": "auto", "uniform": False},
            "shape_color.uniform must be a mapping",
        ),
        (
            {"mode": "invalid", "auto": False},
            "shape_color.mode must be one of 'auto', 'uniform', or 'by_label'",
        ),
    ],
    ids=[
        "root-not-dict",
        "auto-false",
        "uniform-list",
        "by-label-empty-str",
        "bool-shift",
        "empty-label-key",
        "validates-inactive-section",
        "mode-checked-before-auto",
    ],
)
def test_validate_shape_color_rejects_invalid_configs(
    *, config: object, message: str
) -> None:
    with pytest.raises(ValueError, match=message):
        validate_shape_color(config=config)