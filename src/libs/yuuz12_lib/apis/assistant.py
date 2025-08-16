import httpx

from ._api import Yuuz12Api


class Assistant(Yuuz12Api):
    def __init__(self, client: httpx.AsyncClient):
        super().__init__(
            client=client,
            nodes=["Assistant", "Qwen"],
            key_name="Assistant_Qwen"
        )


__all__ = [
    "Assistant"
]