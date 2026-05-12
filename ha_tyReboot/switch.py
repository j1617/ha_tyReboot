import logging
import asyncio
from homeassistant.components.switch import SwitchEntity
from .const import (
    DOMAIN, 
)

from .tyReboot import tyReboot

_LOGGER = logging.getLogger(__name__)

async def async_setup_entry(hass, config_entry, async_add_entities):
    ip = config_entry.data.get('ip')
    name = config_entry.data.get('ip')
    user = config_entry.data.get('user')
    pwd = config_entry.data.get('pwd')

    coordinator = hass.data[DOMAIN][ip]
    my_switch = MyCustomSwitch(coordinator, hass, config_entry, ip, name, user, pwd)
    async_add_entities([my_switch], False) 
        
class MyCustomSwitch(SwitchEntity):
    def __init__(self, coordinator, hass, entry, ip, name, user, pwd):
        super().__init__()
        self.coordinator = coordinator
        self.hass = hass
        self.entry = entry
        self.user = user
        self.pwd = pwd
        self._ip = ip
        self._name = name
        self._state = True
    
    @property
    def name(self):
        return self._name

    @property
    def unique_id(self):
        return self._ip

    @property
    def device_info(self):
        _LOGGER.debug("Data will be update every %s", self.coordinator.data)
        return {
            "identifiers": {(DOMAIN, self.coordinator.data["ip"])},
            "name": self.coordinator.data["name"],
            # 其他设备信息
        }
    
    @property
    def is_on(self):
        """Return true if the switch is on."""
        return self._state
    
    async def set_state(self, state):
        self._state = state

    async def async_turn_on(self, **kwargs):
        """Turn the switch on."""
        self._state = True
        self.schedule_update_ha_state()
        self.device_state_attributes
        _LOGGER.info(f"设备的ip: {self._ip}")

        tr = tyReboot(self.hass, self.entry, self._ip, self.user, self.pwd)
        token, cookie = await tr.login()
        await tr.reboot(token, cookie)
        logging.info('Reboot Success!')

        _LOGGER.info("---------------switch async_turn_on----------------")

    async def async_turn_off(self, **kwargs):
        """Turn the switch off."""
        self._state = False
        self.schedule_update_ha_state()
        self.device_state_attributes
        _LOGGER.info(f"设备的ip: {self._ip}")

        tr = tyReboot(self.hass, self.entry, self._ip, self.user, self.pwd)
        token, cookie = await tr.login()
        await tr.reboot(token, cookie)
        logging.info('Reboot Success!')
   
        _LOGGER.info("---------------switch async_turn_off----------------")

