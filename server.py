
import asyncio
import sys
import os

from cloudlink import server
from cloudlink.server.protocols import clpv4

# Correctif Windows (inutile sur Render, mais conservé pour les tests locaux)
if sys.platform == "win32":
    asyncio.set_event_loop_policy(
        asyncio.WindowsSelectorEventLoopPolicy()
    )

# Création du serveur
srv = server()
srv.logging.basicConfig(level=srv.logging.INFO)

# Activation du protocole CLPv4
protocol = clpv4(srv)

# Configuration Render
HOST = "0.0.0.0"
PORT = int(os.environ.get("PORT", 3000))

# Démarrage
print(f"CloudLink server started on {HOST}:{PORT}")

srv.run(ip=HOST, port=PORT)
