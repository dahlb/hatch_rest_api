"""Every device reports its firmware version through the shared base class."""

import pytest

from hatch_rest_api import (
    RestBaby,
    RestIot,
    RestMini,
    Restore,
    RestoreIot,
    RestoreV4,
    RestoreV5,
    RestPlus,
)
from hatch_rest_api.shadow_client_subscriber import ShadowClientSubscriberMixin

from .device_fakes import recording_device
from .test_restore import _restore

DEVICE_CLASSES = [RestMini, RestPlus, RestIot, RestBaby, RestoreIot, RestoreV4, RestoreV5, Restore]


def test_the_shared_base_class_declares_firmware_version() -> None:
    """Code typed against the base class can read firmware_version."""
    assert ShadowClientSubscriberMixin.firmware_version is None


@pytest.mark.parametrize("device_class", DEVICE_CLASSES)
def test_firmware_version_comes_from_the_shadow(
    device_class: type[ShadowClientSubscriberMixin],
) -> None:
    """Each device starts without a version and reads it from deviceInfo.f."""
    # The original Restore keeps more state, which only its constructor sets up.
    device = _restore()[0] if device_class is Restore else recording_device(device_class)
    assert device.firmware_version is None

    device._update_local_state({"deviceInfo": {"f": "5.12.0"}})

    assert device.firmware_version == "5.12.0"
