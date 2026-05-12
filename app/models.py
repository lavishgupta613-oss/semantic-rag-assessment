from dataclasses import dataclass
from typing import List

@dataclass
class SearchResult:
    document: str
    score: float

@dataclass
class BenchmarkResult:
    query: str
    strategy_a_results: List[str]
    strategy_b_results: List[str]