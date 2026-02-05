# FORECASTAI V3.2 - SPÉCIFICATIONS

## CHANGES MAJEURS DEPUIS V2.0 :
1. **Nouvelle Feature** : `social_trend_score` (v3.0)
   - Source : API Twitter/Instagram (partenariat DataTrend)
   - Poids dans modèle : 0.25 (très élevé)
   - Problème connu : Mesure les mentions, pas l'intention d'achat

2. **Nouvelle Feature** : `influencer_impact` (v3.1)
   - Source : Analyse 50 influenceurs mode
   - Poids : 0.18
   - Bug détecté : Double comptage avec `social_trend_score`

3. **Modification** : `weather_sensitivity` (v3.2)
   - Algorithme changé : Simple threshold → ML complexe
   - Résultat : Surestime l'impact du froid de 3x

## FEATURES UTILISÉES :
1. historical_sales (poids: 0.15)
2. price_elasticity (0.12)
3. competitor_pricing (0.10)
4. **social_trend_score (0.25)** ← NOUVEAU & PROBLÉMATIQUE
5. **influencer_impact (0.18)** ← NOUVEAU & PROBLÉMATIQUE
6. **weather_sensitivity (0.20)** ← MODIFIÉ PROBLÉMATIQUE

## DONNÉES D'ENTRAÎNEMENT :
- Période : Janvier 2021 - Juin 2023
- Produits : 500 SKUs historiques
- **Problème** : Pas de données hiver 2023 (trop récent)
- **Biais** : Surnourri sur les succès viraux (rare)

## VALIDATION PRÉ-DÉPLOIEMENT :
- Tests : Seulement sur 10 produits test
- Période : Été 2023 (saison différente)
- Résultat : MAPE 22% (accepté car "innovant")
- Avertissement DS : "Risque de sur-interprétation signaux sociaux"