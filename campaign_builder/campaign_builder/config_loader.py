import json

from .models import CadencePhase, CampaignConfig, Hook, PlatformProfile


def load_campaign(path: str) -> CampaignConfig:
    with open(path) as f:
        raw = json.load(f)

    phases = [CadencePhase(**p) for p in raw["cadence_phases"]]
    platforms = [PlatformProfile(**p) for p in raw["platforms"]]
    hooks = [Hook(**h) for h in raw["hook_bank"]]

    return CampaignConfig(
        name=raw["name"],
        product_name=raw["product_name"],
        affiliate_link=raw["affiliate_link"],
        start_date=raw["start_date"],
        cadence_phases=phases,
        platforms=platforms,
        hook_bank=hooks,
    )
