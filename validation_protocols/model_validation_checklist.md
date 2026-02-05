# CHECKLIST DE VALIDATION MODÈLE (C2.2)

## AVANT DÉPLOIEMENT :
- [ ] Backtesting sur 3+ saisons historiques
- [ ] Test de sensibilité features (chacune < 0.3)
- [ ] Validation cross-saisonnière (été vs hiver)
- [ ] Test de robustesse aux outliers
- [ ] Comparaison avec baseline (règles métier)
- [ ] Audit biais (features sensibles)
- [ ] Test worst-case scenario (+30% météo douce)

## POST-DÉPLOIEMENT (MONITORING) :
- [ ] Tracking MAPE quotidien (alerte si > 20%)
- [ ] Tracking biais (alerte si > 10%)
- [ ] Dérive conceptuelle détection hebdomadaire
- [ ] A/B test avec ancienne version
- [ ] Feedback loop avec équipe terrain

## GARDE-FOUS :
1. **Circuit-breaker** : Arrêt auto si erreur > 50%
2. **Human-in-the-loop** : Validation humaine si incertitude > 30%
3. **Rollback automatique** : Si perf dégrade 2 jours consécutifs
4. **Transparence** : Dashboard erreurs accessible business