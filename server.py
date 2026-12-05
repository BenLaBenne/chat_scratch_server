
import asyncio
import sys
import os

from cloudlink import server
from cloudlink.server.protocols import clpv4

# Création du serveur
srv = server()

# Logs
srv.logging.basicConfig(
    level=srv.logging.INFO
)

# Chargement EXCLUSIF de CLPv4
protocol = clpv4(srv)

# Configuration Render
HOST = "0.0.0.0"
PORT = int(os.environ.get("PORT", 10000))

print(f"CloudLink CLPv4 démarré sur {HOST}:{PORT}")

# Lancement
srv.run(ip=HOST, port=PORT)
