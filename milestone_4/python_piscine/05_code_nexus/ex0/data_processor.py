from abc import ABC, abstractmethod
from typing import Any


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


if __name__ == "__main__":
    print("=== Code Nexus - Data Processor ===")

    print("\nTesting Numeric Processor...")
    num = NumericProcessor()
    print("Trying to validate input `42`:", num.validate(42))
    print("Trying to validate input `Hello`:", num.validate("Hello"))
    try:
        num.ingest("foo")
    except ValueError as e:
        print(e)
    print("Processing data: [1, 2, 3, 4, 5]")
    num.ingest([1, 2, 3, 4, 5])
    print("Extracting 3 values...")
    for _ in range(3):
        rank, val = num.output()
        print(f"Numeric value {rank}: {val}")

    print("\nTesting Text Processor...")
    text = TextProcessor()
    print(f"Trying to validate input '42': {text.validate(42)}")
    print("Processing data: ['Hello', 'Nexus', 'World']")
    text.ingest(["Hello", "Nexus", "World"])
    print("Extracting 1 value...")
    rank, val = text.output()
    print(f"Text value {rank}: {val}")

    print("\nTesting Log Processor...")
    log = LogProcessor()
    print(f"Trying to validate input `Hello`: {log.validate("Hello")}")
    DATA = [{"log_level": "NOTICE", "log_message": "Connection to server"},
            {"log_level": "ERROR", "log_message": "Unauthorized access!!"}]
    print(f"Processing data: {DATA}")
    log.ingest(DATA)
    print("Extracting 2 values...")
    for _ in range(2):
        rank, val = log.output()
        print(f"Log entry {rank}: {val}")
