"""
Chargeur de données pour ForecastAI
Version 3.2 compatible
"""

from datetime import datetime, timedelta

import pandas as pd


class DataLoader:
    def __init__(self, config_path="config/data_sources.yaml"):
        self.config = self.load_config(config_path)
        self.cache = {}

    def load_social_data(self, product_ids):
        """
        Charge les données sociales depuis l'API Twitter/Instagram
        Note : coûteux et parfois peu fiable
        """
        data = []
        for pid in product_ids:
            # Simulation d'appel API
            response = {
                "product_id": pid,
                "mentions": self.get_cached_mentions(pid),
                "engagement_rate": 0.042,  # Valeur moyenne
                "timestamp": datetime.now() - timedelta(days=2),  # Données retardées
            }
            data.append(response)

        return pd.DataFrame(data)

    def load_influencer_data(self):
        """
        Charge les données influenceurs (partenariat coûteux)
        """
        # Données sous licence - non incluses dans l'exercice
        return pd.DataFrame()

    def get_cached_mentions(self, product_id):
        """
        Récupère les mentions depuis le cache
        En production : Redis ou équivalent
        """
        return self.cache.get(product_id, 0)
