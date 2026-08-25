import os
from datetime import datetime, timezone

import httpx
from dotenv import load_dotenv
from fastapi import HTTPException


load_dotenv()


OPENFDA_API_KEY = os.getenv("OPENFDA_API_KEY", "")

OPENFDA_URL = "https://api.fda.gov/drug/label.json"


def first_value(value):

    if isinstance(value, list) and value:
        return value[0]

    return value


def clean_text(value, max_length=1200):

    if not value:
        return None

    if isinstance(value, list):
        text = " ".join(value)
    else:
        text = str(value)

    text = " ".join(text.split())

    if len(text) > max_length:
        return text[:max_length] + "..."

    return text


def extract_openfda_value(openfda, key):

    return first_value(
        openfda.get(key)
    )


def fetch_fda_drug_intelligence(drug_name: str):

    drug_name = drug_name.strip()

    searches = [
        f'openfda.generic_name:"{drug_name}"',
        f'openfda.brand_name:"{drug_name}"',
        f'openfda.substance_name:"{drug_name}"'
    ]

    try:

        with httpx.Client(timeout=12.0) as client:

            result = None

            for search_query in searches:

                params = {
                    "search": search_query,
                    "limit": 1
                }

                if OPENFDA_API_KEY:
                    params["api_key"] = OPENFDA_API_KEY

                response = client.get(
                    OPENFDA_URL,
                    params=params
                )

                if response.status_code == 200:

                    data = response.json()

                    results = data.get(
                        "results",
                        []
                    )

                    if results:
                        result = results[0]
                        break

                elif response.status_code == 404:
                    continue

                elif response.status_code == 429:
                    raise HTTPException(
                        status_code=429,
                        detail="openFDA request limit reached"
                    )

                else:
                    raise HTTPException(
                        status_code=502,
                        detail="openFDA returned an error"
                    )

            if not result:
                return {
                    "found": False,
                    "drugName": drug_name,
                    "message": "No matching FDA drug label found."
                }

            openfda = result.get(
                "openfda",
                {}
            )

            return {
                "found": True,

                "searchedDrug": drug_name,

                "identity": {
                    "genericName":
                        extract_openfda_value(
                            openfda,
                            "generic_name"
                        ),

                    "brandName":
                        extract_openfda_value(
                            openfda,
                            "brand_name"
                        ),

                    "manufacturer":
                        extract_openfda_value(
                            openfda,
                            "manufacturer_name"
                        ),

                    "route":
                        extract_openfda_value(
                            openfda,
                            "route"
                        ),

                    "rxCui":
                        extract_openfda_value(
                            openfda,
                            "rxcui"
                        )
                },

                "fdaLabel": {
                    "indicationsAndUsage":
                        clean_text(
                            result.get(
                                "indications_and_usage"
                            )
                        ),

                    "warnings":
                        clean_text(
                            result.get(
                                "warnings"
                            )
                        ),

                    "boxedWarning":
                        clean_text(
                            result.get(
                                "boxed_warning"
                            )
                        ),

                    "adverseReactions":
                        clean_text(
                            result.get(
                                "adverse_reactions"
                            )
                        ),

                    "drugInteractions":
                        clean_text(
                            result.get(
                                "drug_interactions"
                            )
                        )
                },

                "provenance": {
                    "source":
                        "U.S. FDA openFDA Drug Label API",

                    "retrievedAt":
                        datetime.now(
                            timezone.utc
                        ).isoformat(),

                    "apiKeyUsed":
                        bool(OPENFDA_API_KEY)
                },

                "disclaimer": (
                    "FDA label information is displayed "
                    "for educational purposes only."
                )
            }

    except httpx.RequestError:

        raise HTTPException(
            status_code=502,
            detail="Unable to connect to openFDA"
        )