from abc import ABC, abstractmethod
from typing import List, Dict, Any


class BaseReport(ABC):

    @abstractmethod
    def generate(self, data: List[Dict[str, str]]) -> List[Dict[str, Any]]:
        pass

    @abstractmethod
    def get_headers(self) -> List[str]:
        pass
