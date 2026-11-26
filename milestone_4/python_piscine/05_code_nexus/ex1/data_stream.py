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
    def __init__(self) -> None:
        self.processers: list[DataProcessor] = []

    def register_processor(self, proc: DataProcessor) -> None:
        self.processers.append(proc)

    def process_stream(self, stream: list[typing.Any]) -> None:
        for procc in self.processers :
            if procc.validate():
                procc.ingest(stream)

            else:
                print("DataStream error - Can`t process element in stream:")

    def print_processors_stats(self) -> None:
        print("== DataStream statistics ==")
        print()

if __name__ == "__main__":
    print("=== Code Nexus - Data Stream ===\n")

    print("Initialize Data Stream...")
    num = NumericProcessor()
    num1 = NumericProcessor()
    log = LogProcessor()

    num.ingest([1, 2, 3, 4, 5])
    num1.ingest([1, 2, 3, 4])
    DATA = [{"log_level": "NOTICE", "log_message": "Connection to server"},
            {"log_level": "ERROR", "log_message": "Unauthorized access!!"}]
    log.ingest(DATA)

    d = DataStream()
    d.register_processor(num)
    d.register_processor(num1)
    print(d.processers)
    d.process_stream([num,num1,log])
    d.print_processors_stats()
