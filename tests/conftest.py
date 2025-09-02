import os
import sys
import tempfile
import shutil
from pathlib import Path
from unittest.mock import MagicMock, patch
import pytest


@pytest.fixture
def temp_dir():
    """Create a temporary directory for tests."""
    temp_path = tempfile.mkdtemp()
    yield Path(temp_path)
    shutil.rmtree(temp_path, ignore_errors=True)


@pytest.fixture
def mock_pypackages_dir(temp_dir):
    """Create a mock __pypackages__ directory structure."""
    pypackages_path = temp_dir / "__pypackages__"
    lib_path = pypackages_path / "lib" / f"python{sys.version_info.major}.{sys.version_info.minor}" / "site-packages"
    lib_path.mkdir(parents=True, exist_ok=True)
    return pypackages_path


@pytest.fixture
def mock_site_packages():
    """Mock site.getusersitepackages() function."""
    with tempfile.TemporaryDirectory() as temp_dir:
        with patch('site.getusersitepackages', return_value=temp_dir):
            yield temp_dir


@pytest.fixture
def mock_environ():
    """Provide a clean environment for testing."""
    original_environ = os.environ.copy()
    yield os.environ
    os.environ.clear()
    os.environ.update(original_environ)


@pytest.fixture
def mock_sys_path():
    """Mock sys.path for testing path modifications."""
    original_path = sys.path.copy()
    yield sys.path
    sys.path[:] = original_path


@pytest.fixture
def mock_argv():
    """Mock sys.argv for testing command line arguments."""
    original_argv = sys.argv.copy()
    yield sys.argv
    sys.argv[:] = original_argv


@pytest.fixture
def mock_cwd(temp_dir):
    """Mock current working directory."""
    original_cwd = os.getcwd()
    os.chdir(temp_dir)
    yield temp_dir
    os.chdir(original_cwd)


@pytest.fixture
def mock_file_operations():
    """Mock file operations like open, makedirs, etc."""
    with patch('builtins.open'), \
         patch('os.makedirs'), \
         patch('os.remove'), \
         patch('os.path.exists'):
        yield


@pytest.fixture
def sample_config():
    """Provide sample configuration data for tests."""
    return {
        'python_version': f"{sys.version_info.major}.{sys.version_info.minor}",
        'implementation': sys.implementation.name,
        'platform': sys.platform
    }


@pytest.fixture(autouse=True)
def reset_sysconfig():
    """Reset sysconfig changes after each test."""
    import sysconfig
    original_schemes = getattr(sysconfig, '_INSTALL_SCHEMES', {}).copy()
    yield
    if hasattr(sysconfig, '_INSTALL_SCHEMES'):
        sysconfig._INSTALL_SCHEMES.clear()
        sysconfig._INSTALL_SCHEMES.update(original_schemes)