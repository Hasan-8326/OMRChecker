from pathlib import Path

import pytest

from src.utils.parsing import open_template_with_defaults


SAMPLES_DIR = Path("samples")


def _get_sample_templates():
    return sorted(SAMPLES_DIR.rglob("template.json"))


@pytest.mark.parametrize("template_path", _get_sample_templates(), ids=lambda p: str(p))
def test_sample_templates_are_schema_valid(template_path):
    """Ensure all bundled sample template.json files satisfy the schema.

    This helps catch missing or misspelled keys in any new sample added under
    the samples/ directory, as requested in issue #256.
    """

    # open_template_with_defaults will raise if the template.json is invalid
    # according to TEMPLATE_SCHEMA or other template validations.
    open_template_with_defaults(template_path)
