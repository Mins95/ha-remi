"""Device metadata shared by all REMI entities."""

import pytest
from homeassistant.helpers.device_registry import DeviceInfo

from custom_components.urbanhello_remi_unofficial.const import DOMAIN
from custom_components.urbanhello_remi_unofficial.coordinator import RemiDataUpdateCoordinator
from custom_components.urbanhello_remi_unofficial.entity import RemiEntity


@pytest.mark.parametrize(
    ("readings", "expected"),
    [
        (
            {"name": "Bedroom", "current_firmware_version": 332,
             "uniqueID": "TEST-SERIAL", "ipv4Address": "192.0.2.1"},
            {"name": "Bedroom", "sw_version": "332",
             "serial_number": "TEST-SERIAL", "configuration_url": "http://192.0.2.1"},
        ),
        ({"ipv4Address": "invalid"}, {}),
        ({"current_firmware_version": 0}, {"sw_version": "0"}),
    ],
)
async def test_device_info_uses_typed_fields(hass, mock_api_client, monkeypatch, readings, expected):
    # The minimum supported Core still accepts the deprecated mapping writes.
    monkeypatch.setattr(DeviceInfo, "__setitem__", None, raising=False)
    coordinator = RemiDataUpdateCoordinator(hass, mock_api_client)
    coordinator.data = {"remi": {"objectId": "test-remi", **readings}}

    assert RemiEntity(coordinator).device_info.as_dict() == {
        "identifiers": {(DOMAIN, "test-remi")},
        "manufacturer": "UrbanHello",
        "model": "Remi",
        **expected,
    }
