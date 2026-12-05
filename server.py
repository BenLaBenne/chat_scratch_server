import asyncio
import sys
from cloudlink import server
from cloudlink.server.protocols import clpv4

# Correctif indispensable pour Windows + Python 3.11+
if sys.platform == "win32":
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())

srv = server()
srv.logging.basicConfig(level=srv.logging.INFO)
clpv4 = clpv4(srv)

srv.run(ip="0.0.0.0", port=3000)
