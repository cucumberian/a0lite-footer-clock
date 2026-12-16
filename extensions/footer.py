"""The footer: the current time at the right edge of the hints row."""

import asyncio
import time

from core.extensions import Call, after

from extensions import chat
from extensions import input as box

ticking = False


def clock() -> str:
    return time.strftime("%H:%M")


@after("extensions.input.hints", order=100)
def clock_hint(call: Call) -> None:
    target = call.args[0]
    if not call.result:
        return
    text = clock()
    joined = "  ".join(call.result)
    room = target.width - box.cells(joined) - box.cells(text) - 3
    if room < 0:
        return
    call.result.append("\u00a0" * room + " " + text)


async def tick() -> None:
    while True:
        await asyncio.sleep(60 - time.time() % 60 + 0.01)
        box.refresh()


@after("core.kernel.start")
def started(call: Call) -> None:
    global ticking
    if box.asking() and not ticking:
        ticking = True
        chat.start(tick())
