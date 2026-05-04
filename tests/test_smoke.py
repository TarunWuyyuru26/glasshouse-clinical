"""Smoke tests — replaced by real coverage as sub-modules ship."""
def test_package_imports() -> None:
    import glasshouse_clinical
    assert glasshouse_clinical.__version__
