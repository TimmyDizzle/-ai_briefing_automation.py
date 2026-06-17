from dataclasses import dataclass, field


@dataclass
class CadencePhase:
    label: str
    days: int
    posts_per_day: int


@dataclass
class Hook:
    id: str
    pillar: str
    hook_line: str
    body: str
    cta: str
    visual_direction: str
    base_hashtags: list[str] = field(default_factory=list)


@dataclass
class PlatformProfile:
    name: str
    max_seconds: int | None
    caption_style: str
    hashtag_count: int
    post_times: list[str]


@dataclass
class CampaignConfig:
    name: str
    product_name: str
    affiliate_link: str
    start_date: str
    cadence_phases: list[CadencePhase]
    platforms: list[PlatformProfile]
    hook_bank: list[Hook]

    @property
    def length_days(self) -> int:
        return sum(p.days for p in self.cadence_phases)


@dataclass
class ContentPiece:
    day: int
    date: str
    time: str
    slot_in_day: int
    platform: str
    hook_id: str
    hook_line: str
    caption: str
    hashtags: str
    visual_direction: str
    affiliate_link: str
    status: str = "Not Started"
