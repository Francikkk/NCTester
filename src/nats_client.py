import asyncio
import json

import nats
from nats.aio.msg import Msg

nats_address = input("Enter NATS address: ") or "localhost"
nats_port = input("Enter NATS port: ") or "4223"


async def main() -> None:
    nc = await nats.connect(f"nats://{nats_address}:{nats_port}")

    async def message_handler(msg: Msg) -> None:
        data = msg.data.decode()
        try:
            parsed = json.loads(data)
            pretty = json.dumps(parsed, indent=2)
            print(f"Received on '{msg.subject}':\n{pretty}\n")
        except json.JSONDecodeError:
            print(f"Received on '{msg.subject}': {data}\n")

    await nc.subscribe(">", cb=message_handler)

    print("Listening for messages. Press Ctrl+C to exit.")

    try:
        while True:
            await asyncio.sleep(1)
    except KeyboardInterrupt:
        print("\nInterrupted by user, shutting down...")
    finally:
        await nc.close()


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\nInterrupted by user, shutting down...")
        pass
