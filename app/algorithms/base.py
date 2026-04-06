from __future__ import annotations

from abc import ABC, abstractmethod

from app.models import AlgorithmMeta, Highlight, Step


class Algorithm(ABC):
    @abstractmethod
    def meta(self) -> AlgorithmMeta:
        ...

    @abstractmethod
    def run(self, input_data: list | dict) -> list[Step]:
        ...

    @abstractmethod
    def default_input(self) -> list | dict:
        ...

    def _step(
        self,
        index: int,
        description: str,
        state: dict,
        highlights: list[Highlight],
        action: str,
    ) -> Step:
        return Step(
            index=index,
            description=description,
            state=state,
            highlights=highlights,
            action=action,
        )
