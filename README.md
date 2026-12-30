# Mon premier serveur MCP (FastMCP)

Mini-projet d'apprentissage pour comprendre le fonctionnement du **Model Context Protocol (MCP)** en Python et le brancher à VS Code (mode Agent).

## Ce que j'ai appris
- Différence entre un **LLM** (raisonnement) et un **Agent** (boucle d'actions avec outils).
- Différence entre un serveur MCP **distant (`http`)** et **local (`stdio`)**.
- Comment exposer une fonction Python comme outil pour un agent via `@mcp.tool()`.

## Outil disponible
- **`calculer_conges_restants(solde_initial: int, jours_pris: int)`** : calcule les jours de congés restants ou signale un solde insuffisant.

## Installation et lancement
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt