import os
from dataclasses import dataclass
from typing import Dict, List

WIS2_BROKER_HOST = os.getenv("WIS2_BROKER_HOST", "globalbroker.meteo.fr")
WIS2_BROKER_PORT = int(os.getenv("WIS2_BROKER_PORT", "8883"))
WIS2_BROKER_USER = os.getenv("WIS2_BROKER_USER", "everyone")
WIS2_BROKER_PASS = os.getenv("WIS2_BROKER_PASS", "everyone")
WIS2_TOPIC_SYNOP = "cache/a/wis2/+/data/core/weather/surface-based-observations/synop"

OPENMETEO_ENSEMBLE_URL = "https://ensemble-api.open-meteo.com/v1/ensemble"

TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")
TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID", "")

# How often to check each model for new data (seconds)
MODEL_POLL_INTERVAL = int(os.getenv("MODEL_POLL_INTERVAL", "300"))  # 5 min
FAST_POLL_INTERVAL = int(os.getenv("FAST_POLL_INTERVAL", "60"))     # 1 min

@dataclass
class CityConfig:
    name: str
    lat: float
    lon: float
    wmo_station_ids: List[str]

CITIES: Dict[str, CityConfig] = {
    "london": CityConfig("London", 51.5074, -0.1278, ["0-20000-0-03772"]),
    "toronto": CityConfig("Toronto", 43.6532, -79.3832, ["0-20000-0-71624"]),
    "paris": CityConfig("Paris", 48.8566, 2.3522, ["0-20000-0-07156"]),
    "munich": CityConfig("Munich", 48.1351, 11.5820, ["0-20000-0-10866"]),
}

LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
