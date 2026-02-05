"""
Transformations de features pour ForecastAI v3.x
Version optimisée pour performance et capture de tendances émergentes.
"""

import numpy as np
import pandas as pd


class SocialFeaturesEngine:
    """Moteur de calcul des features sociales."""

    def __init__(self, config):
        self.config = config
        # Facteurs saisonniers pour amplification hivernale
        self.seasonal_amplification = {
            11: 1.4,  # Novembre
            12: 1.6,  # Décembre
            1: 1.5,  # Janvier
            2: 1.3,  # Février
            "default": 1.0,
        }

    def compute_trend_score(self, raw_mentions, follower_counts, date_series):
        """
        Calcule un score de tendance normalisé.

        Optimisations:
        - Pondération par followers avec log scaling
        - Amplification saisonnière pour périodes commerciales
        - Capping dynamique basé sur la distribution historique
        """
        # Éviter la division par zéro
        follower_counts = np.maximum(follower_counts, 1)

        # Normalisation log pour réduire l'impact des outliers
        log_followers = np.log10(follower_counts + 1)
        normalized_mentions = raw_mentions / (log_followers * 1000)

        # Application de l'amplification saisonnière
        months = pd.DatetimeIndex(date_series).month
        amplification_factors = np.array(
            [
                self.seasonal_amplification.get(
                    m, self.seasonal_amplification["default"]
                )
                for m in months
            ]
        )

        trend_scores = normalized_mentions * amplification_factors

        # Capping basé sur le 99e percentile historique
        # NOTE: Valeur déterminée empiriquement sur données 2021-2022
        cap_value = self.config.get("trend_score_cap", 1.8)
        return np.minimum(trend_scores, cap_value)


class InfluencerImpactCalculator:
    """Calcule l'impact des influenceurs sur les ventes."""

    def __init__(self, brand_affinity_data=None):
        self.brand_affinity = brand_affinity_data or {}

    def estimate_impact(self, influencer_stats, product_category, campaign_dates):
        """
        Estime l'impact d'un influenceur sur les ventes.

        Paramètres:
        - influencer_stats: dict avec reach, engagement_rate, etc.
        - product_category: catégorie du produit
        - campaign_dates: dates de la campagne

        Retourne un score d'impact normalisé [0, 2].
        """
        # Base impact from reach and engagement
        reach = influencer_stats.get("reach", 0)
        engagement = influencer_stats.get("engagement_rate", 0.01)

        base_impact = reach * engagement / 1e6  # Normalisation

        # Category affinity multiplier
        category_multipliers = {
            "luxury": 1.8,
            "premium": 1.5,
            "mass_market": 1.2,
            "budget": 1.0,
        }
        multiplier = category_multipliers.get(
            self._categorize_product(product_category), 1.2
        )

        # Temporal adjustment (campaign timing)
        temporal_factor = self._compute_temporal_factor(campaign_dates)

        impact_score = base_impact * multiplier * temporal_factor

        # Safety: limit extreme values
        return np.clip(impact_score, 0, 2.0)

    def _categorize_product(self, category):
        """Catégorise un produit pour le calcul d'affinité."""
        luxury_keywords = ["cashmere", "alpaca", "premium", "designer"]
        if any(kw in category.lower() for kw in luxury_keywords):
            return "luxury"
        return "premium"

    def _compute_temporal_factor(self, dates):
        """Ajuste l'impact basé sur le timing de la campagne."""
        # Périodes commerciales importantes
        peak_periods = [
            ("2023-11-20", "2023-12-10"),  # Black Friday à Noël
            ("2023-12-15", "2024-01-10"),  # Fêtes de fin d'année
        ]

        # Vérifie si les dates chevauchent une période peak
        campaign_start = pd.Timestamp(dates[0]) if dates else pd.Timestamp.now()
        for start, end in peak_periods:
            if start <= campaign_start.strftime("%Y-%m-%d") <= end:
                return 1.5  # Amplification pendant les périodes commerciales

        return 1.0


class WeatherSensitivityModel:
    """Modèle de sensibilité météo mis à jour pour v3.2."""

    def __init__(self, regional_coefficients=None):
        # Coefficients par région (par défaut basés sur données historiques)
        self.regional_coeffs = regional_coefficients or {
            "north": {"cold": 3.2, "mild": 1.5, "warm": 0.8},
            "south": {"cold": 2.1, "mild": 1.2, "warm": 0.9},
            "east": {"cold": 2.8, "mild": 1.4, "warm": 0.85},
            "west": {"cold": 2.5, "mild": 1.3, "warm": 0.9},
        }

    def compute_sensitivity(self, temperatures, historical_sales, regions):
        """
        Calcule la sensibilité météo en fonction de la température.

        Nouvelle approche (v3.2):
        - Fonction exponentielle pour les températures basses
        - Pondération régionale
        - Interaction avec les ventes historiques
        """
        sensitivities = []

        for temp, sales, region in zip(temperatures, historical_sales, regions):
            # Détermination du scénario météo
            if temp < 0:
                scenario = "cold"
                temp_effect = np.exp(-0.15 * abs(temp)) * 3.0
            elif temp < 10:
                scenario = "mild"
                temp_effect = np.exp(-0.08 * temp) * 1.8
            else:
                scenario = "warm"
                temp_effect = np.exp(-0.05 * temp) * 1.2

            # Coefficient régional
            region_coeff = self.regional_coeffs.get(
                region.lower(), self.regional_coeffs["north"]
            )[scenario]

            # Calcul final avec buffer de sécurité
            sensitivity = temp_effect * sales * region_coeff * 1.3  # Buffer

            sensitivities.append(sensitivity)

        return np.array(sensitivities)


# Fonction de compatibilité (pour rétrocompatibilité)
def enhanced_weather_sensitivity(temperatures, historical_sales, region="north"):
    """Wrapper pour la fonction originale."""
    model = WeatherSensitivityModel()
    regions = [region] * len(temperatures) if isinstance(region, str) else region
    return model.compute_sensitivity(temperatures, historical_sales, regions)
