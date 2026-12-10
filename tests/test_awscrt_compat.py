"""Tests for the shim that keeps the package importable over a skewed awscrt."""

import logging
import subprocess
import sys
from types import SimpleNamespace

from awscrt import io
import pytest

from hatch_rest_api import _awscrt_compat

_JITTER_MODE = "ExponentialBackoffJitterMode"


@pytest.fixture
def stale_io(monkeypatch: pytest.MonkeyPatch) -> None:
    """Make the resident awscrt.io look like a pre-0.37 one, without the enum."""
    monkeypatch.delattr(io, _JITTER_MODE)
    monkeypatch.delitem(sys.modules, "awscrt.mqtt5", raising=False)


def test_consistent_install_is_left_alone(caplog: pytest.LogCaptureFixture) -> None:
    """A current awscrt.io already has the enum, so nothing is patched or logged."""
    original = getattr(io, _JITTER_MODE)

    assert _awscrt_compat.ensure_exponential_backoff_jitter_mode() is False
    assert getattr(io, _JITTER_MODE) is original
    assert not caplog.records


@pytest.mark.usefixtures("stale_io")
def test_stale_io_gets_the_mirror_enum(caplog: pytest.LogCaptureFixture) -> None:
    """Without a resident awscrt.mqtt5, awscrt.io gets the mirrored enum."""
    with caplog.at_level(logging.WARNING):
        assert _awscrt_compat.ensure_exponential_backoff_jitter_mode() is True

    jitter_mode = getattr(io, _JITTER_MODE)
    assert jitter_mode is _awscrt_compat.ExponentialBackoffJitterMode
    assert "restart to load a consistent awscrt" in caplog.text


@pytest.mark.usefixtures("stale_io")
def test_stale_io_prefers_resident_mqtt5_enum(monkeypatch: pytest.MonkeyPatch) -> None:
    """A resident pre-0.37 awscrt.mqtt5 supplies its own enum, so both halves share it."""
    resident_enum = object()
    monkeypatch.setitem(
        sys.modules, "awscrt.mqtt5", SimpleNamespace(ExponentialBackoffJitterMode=resident_enum)
    )

    assert _awscrt_compat.ensure_exponential_backoff_jitter_mode() is True
    assert getattr(io, _JITTER_MODE) is resident_enum


@pytest.mark.usefixtures("stale_io")
def test_patches_only_once() -> None:
    """Once patched, a second call finds the enum and does nothing."""
    assert _awscrt_compat.ensure_exponential_backoff_jitter_mode() is True
    assert _awscrt_compat.ensure_exponential_backoff_jitter_mode() is False


def test_mirror_matches_awscrt() -> None:
    """The mirrored enum has the same members and values as awscrt's own."""
    real = {member.name: member.value for member in getattr(io, _JITTER_MODE)}
    mirror = {member.name: member.value for member in _awscrt_compat.ExponentialBackoffJitterMode}
    assert mirror == real


def test_package_imports_over_stale_resident_io() -> None:
    """Reproduce dahlb/ha_hatch#400 in a fresh interpreter.

    awscrt.io is imported first and stripped of the enum, standing in for a
    pre-0.37 module left resident after awscrt was upgraded on disk. Importing
    the package, which loads the newer awscrt.mqtt, must still succeed.
    """
    script = (
        "import awscrt.io\n"
        f"del awscrt.io.{_JITTER_MODE}\n"
        "import hatch_rest_api\n"
        "from hatch_rest_api import util_bootstrap\n"
    )
    result = subprocess.run(  # noqa: S603
        [sys.executable, "-c", script], capture_output=True, text=True, check=False
    )
    assert result.returncode == 0, result.stderr
