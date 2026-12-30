"""Synthetic aggregate-review arithmetic; not a prediction model."""
from dataclasses import dataclass

@dataclass(frozen=True)
class ReviewSummary:
    investigate: int
    structural: int
    noise: int

    def __post_init__(self):
        if any(type(x) is not int or x < 0 for x in (self.investigate, self.structural, self.noise)):
            raise ValueError("Counts must be non-negative integers")
        if self.total == 0:
            raise ValueError("At least one reviewed case is required")

    @property
    def total(self) -> int:
        return self.investigate + self.structural + self.noise

    def rates(self) -> dict[str, float]:
        return {
            "investigation_candidate": self.investigate / self.total,
            "structural": self.structural / self.total,
            "noise": self.noise / self.total,
        }

if __name__ == "__main__":
    # Invented counts solely for an educational arithmetic example.
    summary = ReviewSummary(7, 15, 3)
    print(f"Reviewed cases: {summary.total}")
    for label, rate in summary.rates().items():
        print(f"{label}: {rate:.1%}")
    print("Invented example only; not actual project data or performance.")
