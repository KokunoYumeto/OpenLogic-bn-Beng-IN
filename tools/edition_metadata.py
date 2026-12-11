"""Identity of the fully reviewed V2 Bengali edition."""
from datetime import date, datetime
import json

EDITION_DATE = "2026-11-29"
MODIFIED_UTC = EDITION_DATE + "T00:00:00Z"
FIXED_ZIP_TIME = (*date.fromisoformat(EDITION_DATE).timetuple()[:3], 0, 0, 0)
SOURCE_DATE_EPOCH = str(int(datetime.fromisoformat(MODIFIED_UTC.replace("Z", "+00:00")).timestamp()))
SOURCE_REVISION = "2e19d0957dca5effe1e739efb13018573bbc41ce"
REVIEW_MODEL = "GPT-6 Astra (ChatGPT Pro mode)"
REVIEW_EFFORT = "ChatGPT Pro mode"
HISTORICAL_TRANSLATION_MODELS = ["gpt-5.6-sol", "gpt-6-sol"]

def metadata():
    return dict(schema="openlogic-bn-edition-identity/2", edition_date=EDITION_DATE,
                modified_utc=MODIFIED_UTC, source_date_epoch=SOURCE_DATE_EPOCH,
                source_revision=SOURCE_REVISION, review_model=REVIEW_MODEL,
                review_effort=REVIEW_EFFORT,
                historical_translation_models=HISTORICAL_TRANSLATION_MODELS)

if __name__ == '__main__':
    print(json.dumps(metadata()))
