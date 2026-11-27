#!/usr/bin/env python3
"""WebSocket server that broadcasts every message to all connected clients."""
import asyncio

import websockets
from websockets.exceptions import ConnectionClosed

connected_clients = set()


async def send_safe(client, message):
    """Send to one client, dropping it if its connection is closed."""
    try:
        await client.send(message)
    except ConnectionClosed:
        connected_clients.discard(client)


async def broadcast(message):
    """Send message to every currently connected client."""
    clients = list(connected_clients)
    if clients:
        await asyncio.gather(*(send_safe(c, message) for c in clients))


async def connection_handler(websocket):
    """Register the client, broadcast B:<msg> for each message, unregister."""
    connected_clients.add(websocket)
    try:
        async for message in websocket:
            await broadcast(f"B:{message}")
    except ConnectionClosed:
        pass
    finally:
        connected_clients.discard(websocket)


async def main():
    """Start the server and run forever."""
    async with websockets.serve(connection_handler, "127.0.0.1", 8765):
        await asyncio.Future()


if __name__ == "__main__":
    asyncio.run(main())
