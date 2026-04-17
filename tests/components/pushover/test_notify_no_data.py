"""Test sending pushover notification without data section."""

from unittest.mock import MagicMock

from homeassistant.components.pushover import DOMAIN
from homeassistant.core import HomeAssistant

from tests.common import MockConfigEntry


async def test_send_message_without_data(
    hass: HomeAssistant, mock_pushover: MagicMock, mock_send_message: MagicMock
) -> None:
    """Test sending a message without data section."""
    entry = MockConfigEntry(
        domain=DOMAIN,
        data={
            "name": "pushover",
            "api_key": "API_KEY",
            "user_key": "USER_KEY",
        },
    )
    entry.add_to_hass(hass)

    await hass.config_entries.async_setup(entry.entry_id)
    await hass.async_block_till_done()

    await hass.services.async_call(
        "notify",
        "pushover",
        {"message": "Hello"},
        blocking=True,
    )

    mock_send_message.assert_called_once_with(
        user="USER_KEY",
        message="Hello",
        device="",
        title="Home Assistant",
        url=None,
        url_title=None,
        image=None,
        priority=None,
        retry=None,
        expire=None,
        callback_url=None,
        timestamp=None,
        sound=None,
        html=0,
        ttl=None,
    )
