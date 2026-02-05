"""
Vérifie la fraîcheur des données sociales.
Exécuté quotidiennement dans le pipeline.
"""


def check_social_data_freshness(data_df):
    """
    Analyse la fraîcheur des données sociales collectées.
    Retourne un score de 0-100.
    """
    freshness_scores = []

    # Vérifie les timestamps
    if "collection_timestamp" in data_df.columns:
        current_time = pd.Timestamp.now()
        data_age_hours = (
            current_time - data_df["collection_timestamp"]
        ).dt.total_seconds() / 3600

        # Score basé sur l'âge des données
        # < 24h: 100, 24-48h: 80, 48-72h: 60, >72h: 40
        age_score = 100 - (data_age_hours.clip(upper=72) * 0.83)
        freshness_scores.append(age_score.mean())

    # Vérifie la complétude
    completeness = data_df.notna().mean().mean()
    freshness_scores.append(completeness * 100)

    # Vérifie la cohérence temporelle
    if "post_date" in data_df.columns and "collection_date" in data_df.columns:
        time_gap = (data_df["collection_date"] - data_df["post_date"]).dt.days
        consistency_score = 100 - (
            time_gap.mean() * 10
        )  # -10 points par jour de retard
        freshness_scores.append(max(consistency_score, 0))

    return np.mean(freshness_scores) if freshness_scores else 50


# Exemple de sortie d'exécution (dans un fichier de log)
# 2023-11-15: Social data freshness score: 68/100 (dégradé, moyenne 72h de retard)
