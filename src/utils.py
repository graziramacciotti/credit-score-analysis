"""
Shared helper functions for analysis notebooks.

Provides data loading, common visualizations, and formatting
utilities used across notebooks 01-03.
"""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

DATA_PATH = Path(__file__).parent.parent / "data" / "credit_scores.csv"

COLORS = {
    "primary": "#2E5090",
    "secondary": "#5B9BD5",
    "accent": "#E74C3C",
    "positive": "#2ecc71",
    "negative": "#e74c3c",
}

NIVEL_RISCO_ORDER = ["baixo", "medio", "alto", "muito_alto"]
NIVEL_RISCO_COLORS = {
    "baixo": "#2ecc71",
    "medio": "#f1c40f",
    "alto": "#e67e22",
    "muito_alto": "#e74c3c",
}


def load_data(path: str | Path | None = None) -> pd.DataFrame:
    file_path = Path(path) if path else DATA_PATH
    df = pd.read_csv(file_path)
    print(f"Loaded {len(df)} records with {len(df.columns)} columns")
    print(f"Columns: {', '.join(df.columns)}")
    return df


def numeric_features(df: pd.DataFrame) -> list[str]:
    exclude = {"score", "nivel_risco", "nome", "historico_pagamentos"}
    return [c for c in df.select_dtypes(include="number").columns if c not in exclude]


def plot_score_distribution(df: pd.DataFrame) -> None:
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.hist(df["score"], bins=30, edgecolor="white", color=COLORS["primary"], alpha=0.85)
    ax.set_xlabel("Score de Crédito")
    ax.set_ylabel("Quantidade")
    ax.set_title("Distribuição dos Scores de Crédito Simulados")

    # Add risk zone backgrounds
    ax.axvspan(0, 400, alpha=0.08, color=NIVEL_RISCO_COLORS["muito_alto"])
    ax.axvspan(400, 600, alpha=0.08, color=NIVEL_RISCO_COLORS["alto"])
    ax.axvspan(600, 800, alpha=0.08, color=NIVEL_RISCO_COLORS["medio"])
    ax.axvspan(800, 1000, alpha=0.08, color=NIVEL_RISCO_COLORS["baixo"])

    plt.tight_layout()
    plt.show()


def plot_correlation_heatmap(df: pd.DataFrame) -> None:
    features = numeric_features(df) + ["score"]
    corr = df[features].corr()

    fig, ax = plt.subplots(figsize=(10, 8))
    cax = ax.matshow(corr, cmap="coolwarm", vmin=-1, vmax=1)
    fig.colorbar(cax)

    labels = [c.replace("_", " ").title() for c in corr.columns]
    ax.set_xticks(range(len(labels)))
    ax.set_yticks(range(len(labels)))
    ax.set_xticklabels(labels, rotation=45, ha="left", fontsize=9)
    ax.set_yticklabels(labels, fontsize=9)
    ax.set_title("Matriz de Correlação", pad=20)

    # Add values in cells
    for i in range(len(corr)):
        for j in range(len(corr)):
            ax.text(j, i, f"{corr.iloc[i, j]:.2f}", ha="center", va="center", fontsize=8)

    plt.tight_layout()
    plt.show()


def plot_risk_distribution(df: pd.DataFrame) -> None:
    counts = df["nivel_risco"].value_counts()
    ordered = [r for r in NIVEL_RISCO_ORDER if r in counts.index]
    colors = [NIVEL_RISCO_COLORS[r] for r in ordered]

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.bar(ordered, [counts[r] for r in ordered], color=colors, edgecolor="white")
    ax.set_xlabel("Nível de Risco")
    ax.set_ylabel("Quantidade")
    ax.set_title("Distribuição por Nível de Risco")

    for i, r in enumerate(ordered):
        ax.text(i, counts[r] + 2, str(counts[r]), ha="center", fontsize=11, fontweight="bold")

    plt.tight_layout()
    plt.show()
