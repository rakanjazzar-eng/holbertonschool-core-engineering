#!/usr/bin/env python3
"""Minimal WebSocket echo server listening on localhost:8765."""
import asyncio

import websockets


async def connection_handler(websocket):
    """Echo every text message back to the sender."""
    async for message in websocket:
        await websocket.send(message)


async def main():
    """Start the server and run forever."""
    async with websockets.serve(connection_handler, "localhost", 8765):
        await asyncio.Future()


if __name__ == "__main__":
    asyncio.run(main())
