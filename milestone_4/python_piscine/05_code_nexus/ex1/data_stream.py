from abc import ABC, abstractmethod
from typing import Any
import typing


class DataProcessor(ABC):
    def __init__(self) -> None:
        self.store: list[str] = []
        self.total_process: int = 0

    def output(self) -> tuple[int, str]:
        if not self.store:
            return (0, "")
        item = self.store.pop(0)
        return (self.total_process - len(self.store) - 1, item)

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass


class NumericProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__()

    def validate(self, data: Any) -> bool:
        if isinstance(data, bool):
            return False
        if isinstance(data, (int, float)):
            return True
        if isinstance(data, list):
            return all(
                isinstance(x, (int, float)) and not isinstance(x, bool)
                for x in data
            )
        return False

    def ingest(self, data: float | int | list[int | float]) -> None:
        if not self.validate(data):
            raise ValueError(f"Test invalid ingestion of string `{data}` "
                             f"without prior validation:\nGot exception: "
                             f"Improper numeric data")
        items = data if isinstance(data, list) else [data]
        for item in items:
            self.store.append(str(item))
            self.total_process += 1


class TextProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__()

    def validate(self, data: Any) -> bool:
        if isinstance(data, bool):
            return False
        if isinstance(data, (int, float)):
            return False
        if isinstance(data, str):
            return True
        if isinstance(data, list):
            return all(
                isinstance(x, str) and not isinstance(x, bool)
                for x in data
            )
        return False

    def ingest(self, data: str | list[str]) -> None:
        if not self.validate(data):
            raise ValueError(f"Test invalid ingestion of string `{data}` "
                             f"without prior validation:\nGot exception: "
                             f"Improper text data")
        items = data if isinstance(data, list) else [data]
        for item in items:
            self.store.append(str(item))
            self.total_process += 1


class LogProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__()

    def validate(self, data: Any) -> bool:
        if isinstance(data, bool):
            return False
        if isinstance(data, (int, float)):
            return False
        if isinstance(data, str):
            return False
        if isinstance(data, list):
            return all(
                isinstance(x, dict) and not isinstance(x, bool)
                for x in data
            )
        return False

    def ingest(self, data: dict | list[dict]) -> None:
        if not self.validate(data):
            raise ValueError(f"Test invalid ingestion of string `{data}` "
                             f"without prior validation:\nGot exception: "
                             f"Improper Log data")
        items = data if isinstance(data, list) else [data]
        for item in items:
            formatted = f"{item["log_level"]}: {item["log_message"]}"
            self.store.append(str(formatted))
            self.total_process += 1


class DataStream():
    def register_processor(self, proc: DataProcessor) -> None:
        '''method that allows you to register a new data processor to process the data stream.'''
        pass

    def process_stream(self, stream: list[typing.Any]) -> None:
        '''method that will analyze each element of the list received as a parameter and send it
        to the appropriate registered data processor'''
        pass

    def print_processors_stats(self) -> None:
        '''method in order to print stream statistics.'''
        pass

if __name__ == "__main__":
    print("=== Code Nexus - Data Stream ===\n")

    print("Initialize Data Stream...")
    print("== DataStream statistics ==")

