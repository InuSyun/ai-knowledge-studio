from typing import Protocol

class SummaryProvider(Protocol):
    name: str

    def summarize(self, text: str, mode: str, /) -> str: ...
    
class SummaryServices:
    def __init__(self, provider: SummaryProvider) -> None:
        self._provider = provider
        self.provider_name = provider.name

    def summarize(self, text: str, mode:str) -> str:
        return self._provider.summarize(text, mode)  