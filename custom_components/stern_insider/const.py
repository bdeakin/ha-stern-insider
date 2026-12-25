"""Constants for the Stern Insider Connected Leaderboard integration."""

from __future__ import annotations

from datetime import timedelta
from typing import Final

DOMAIN: Final = "stern_insider"
ATTRIBUTION: Final = "Data provided by Stern Insider Connected"

DEFAULT_NAME: Final = "Stern Leaderboard"
DEFAULT_SCAN_INTERVAL: Final = timedelta(minutes=5)
DEFAULT_MAX_SCORES: Final = 10
MIN_SCAN_INTERVAL_SECONDS: Final = 60

CONF_URL: Final = "url"
CONF_MAX_SCORES: Final = "max_scores"

INSIDER_ORIGIN: Final = "https://insider.sternpinball.com"
SHORT_LINK_HOSTS: Final = ("sternlb.com", "www.sternlb.com")

# Next.js server-action IDs for the kiosk page. These can change when Stern
# redeploys; the client rediscovers them from the page bundle on failure.
ACTION_GET_LEADERBOARD: Final = "4071fc2e24625ddf147c68a93bc909bae8e512d1d1"
ACTION_GET_SUITE_SCORES: Final = "401a3fc1353cc434557c995e47c33de6a1a6e587db"
ACTION_GET_GAME_INFO: Final = "0001db5d4a3fa99863ae9a942239fcb2d47853900a"

ACTION_NAME_LEADERBOARD: Final = "getLeaderboard"
ACTION_NAME_SUITE_SCORES: Final = "getLeaderboardSuiteScores"
ACTION_NAME_GAME_INFO: Final = "getGameInfo"
