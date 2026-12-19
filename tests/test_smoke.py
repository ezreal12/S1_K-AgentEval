from importlib.metadata import version

import kagenteval


def test_package_imports_and_version_matches_pyproject() -> None:
    assert hasattr(kagenteval, "__version__")
    assert kagenteval.__version__ == version("kagenteval")
