from mcp.server.mcpserver import MCPServer

# 1. Create an instance of MCPServer
mcp = MCPServer(name="mon-helper")

# 2. On expose un outil que l'agent pourra appeler
@mcp.tool()
def calculer_conges_restants(solde_initial: int, jours_pris: int) -> str:
    """Calcule le nombre de congés restants."""
    solde_restants = solde_initial - jours_pris
    if solde_restants < 0:
        return "Vous avez dépassé votre solde de congés."
    return f"Il vous reste {solde_restants} jours de congés."

# 3. On démarre le serveur en mode stdio (communication locale avec VS Code)

if __name__ == "__main__":
    mcp.run(transport="stdio")