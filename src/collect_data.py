"""
Collect credit scores by generating profiles and calling the API.

Usage:
    python src/collect_data.py
    python src/collect_data.py --count 1000 --output data/credit_scores.csv
"""

import argparse
import logging
import sys
from pathlib import Path

import pandas as pd

from api_client import CreditScoreAPI, APIError
from profile_generator import generate_profile

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)-7s | %(message)s",
    datefmt="%H:%M:%S",
)
logger = logging.getLogger(__name__)

DEFAULT_API_URL = "http://localhost:8000"
DEFAULT_COUNT = 500
DEFAULT_OUTPUT = Path(__file__).parent.parent / "data" / "credit_scores.csv"


def collect(api: CreditScoreAPI, count: int) -> pd.DataFrame:
    """
    Generate profiles, call the API, and return results as a DataFrame.

    Failed API calls are logged and skipped.
    """
    results: list[dict] = []
    failed = 0

    for i in range(count):
        profile = generate_profile()

        try:
            response = api.calcular_score(profile)

            # Flatten profile + response into a single row
            row = {
                "nome": profile["nome"],
                "idade": profile["idade"],
                "renda_mensal": profile["renda_mensal"],
                "dividas_totais": profile["dividas_totais"],
                "historico_pagamentos": profile["historico_pagamentos"],
                "tempo_primeiro_credito_meses": profile["tempo_primeiro_credito_meses"],
                "consultas_ultimos_6_meses": profile["consultas_ultimos_6_meses"],
                "quantidade_contas_bancarias": profile["quantidade_contas_bancarias"],
                "score": response.score,
                "nivel_risco": response.nivel_risco,
            }
            results.append(row)

        except APIError as e:
            logger.warning("Profile %d failed: %s", i, e)
            failed += 1
            continue

        if (i + 1) % 50 == 0:
            logger.info("Collected %d/%d profiles", i + 1, count)

    logger.info("Done: %d succeeded, %d failed", len(results), failed)
    return pd.DataFrame(results)


def main():
    parser = argparse.ArgumentParser(description="Collect credit score data")
    parser.add_argument("--api-url", default=DEFAULT_API_URL, help="API base URL")
    parser.add_argument("--count", type=int, default=DEFAULT_COUNT, help="Number of profiles")
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT, help="Output CSV path")
    args = parser.parse_args()

    args.output.parent.mkdir(parents=True, exist_ok=True)

    api = CreditScoreAPI(args.api_url)

    if not api.health_check():
        logger.error("API not reachable at %s. Is it running?", args.api_url)
        sys.exit(1)

    logger.info("API is online. Collecting %d profiles...", args.count)
    df = collect(api, args.count)

    if df.empty:
        logger.error("No data collected. Exiting.")
        sys.exit(1)

    df.to_csv(args.output, index=False)
    logger.info("Saved %d records to %s", len(df), args.output)


if __name__ == "__main__":
    main()
