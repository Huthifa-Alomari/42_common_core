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
        rank = self.total_process - len(self.store) - 1
        return (rank, item)

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass

    def get_name(self):
        ...


class NumericProcessor(DataProcessor):

    def __init__(self) -> None:
        super().__init__()

    def get_name(self) -> str:
        return "Numeric Processor"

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

    def ingest(self, data: int | float | list[int | float]) -> None:
        if not self.validate(data):
            raise ValueError("Improper numeric data")

        items = data if isinstance(data, list) else [data]

        for item in items:
            self.store.append(str(item))
            self.total_process += 1


class TextProcessor(DataProcessor):

    def __init__(self) -> None:
        super().__init__()

    def get_name(self) -> str:
        return "Text Processor"

    def validate(self, data: Any) -> bool:
        if isinstance(data, str):
            return True

        if isinstance(data, list):
            return all(isinstance(x, str) for x in data)

        return False

    def ingest(self, data: str | list[str]) -> None:
        if not self.validate(data):
            raise ValueError("Improper text data")

        items = data if isinstance(data, list) else [data]

        for item in items:
            self.store.append(item)
            self.total_process += 1


class LogProcessor(DataProcessor):

    def __init__(self) -> None:
        super().__init__()

    def get_name(self) -> str:
        return "Log Processor"

    def validate(self, data: Any) -> bool:
        if isinstance(data, dict):
            return (
                "log_level" in data
                and "log_message" in data
                and isinstance(data["log_level"], str)
                and isinstance(data["log_message"], str)
                and all(
                    isinstance(k, str) and isinstance(v, str)
                    for k, v in data.items()
                )
            )

        if isinstance(data, list):
            return all(
                isinstance(item, dict)
                and "log_level" in item
                and "log_message" in item
                and isinstance(item["log_level"], str)
                and isinstance(item["log_message"], str)
                and all(
                    isinstance(k, str) and isinstance(v, str)
                    for k, v in item.items()
                )
                for item in data
            )

        return False

    def ingest(self, data: dict[str, str] |
               list[dict[str, str]]) -> None:
        if not self.validate(data):
            raise ValueError("Improper log data")

        items = data if isinstance(data, list) else [data]

        for item in items:
            formatted = (
                f"{item['log_level']}: {item['log_message']}"
            )
            self.store.append(formatted)
            self.total_process += 1


class DataStream:

    def __init__(self) -> None:
        self.processors: list[DataProcessor] = []

    def register_processor(self, proc: DataProcessor) -> None:
        self.processors.append(proc)

    def process_stream(self, stream: list[typing.Any]) -> None:
        for element in stream:
            for proc in self.processors:
                if proc.validate(element):
                    proc.ingest(element)
                    break
            else:
                print(
                    "DataStream error - Can't process element "
                    f"in stream: {element}"
                )

    def print_processors_stats(self) -> None:
        print("== DataStream statistics ==")

        if not self.processors:
            print("No processor found, no data")
            return

        for proc in self.processors:
            print(
                f"{proc.get_name()}: total "
                f"{proc.total_process} items processed, "
                f"remaining {len(proc.store)} on processor"
            )


if __name__ == "__main__":
    print("=== Code Nexus - Data Stream ===\n")

    print("Initialize Data Stream...")
    d = DataStream()

    d.print_processors_stats()

    num = NumericProcessor()
    text = TextProcessor()
    log = LogProcessor()

    DATA = [
        "Hello world",
        [3.14, -1, 2.71],
        [
            {
                "log_level": "WARNING",
                "log_message": "Telnet access! Use ssh instead"
            },
            {
                "log_level": "INFO",
                "log_message": "User wil is connected"
            }
        ],
        42,
        ["Hi", "five"]
    ]

    print("\nRegistering Numeric Processor")
    d.register_processor(num)

    print("\nSend first batch of data on stream:", DATA)
    d.process_stream(DATA)

    d.print_processors_stats()

    print("\nRegistering other data processors")
    d.register_processor(text)
    d.register_processor(log)

    print("\nSend the same batch again")
    d.process_stream(DATA)

    d.print_processors_stats()

    print(
        "\nConsume some elements from the data processors: "
        "Numeric 3, Text 2, Log 1"
    )

    for _ in range(3):
        num.output()

    for _ in range(2):
        text.output()

    for _ in range(1):
        log.output()

    d.print_processors_stats()
