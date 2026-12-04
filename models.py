"""Data design for the Smart Courier Planner (Phase 1)."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Parcel:
    """One parcel to be delivered.

    id          : unique parcel number
    weight      : integer kg (knapsack 'weight')
    priority    : 1 (low) .. 5 (express)
    deadline    : delivery deadline in hours from dispatch
    destination : graph node (customer location) the parcel goes to
    """
    id: int
    weight: int
    priority: int
    deadline: float
    destination: int

    @property
    def value(self) -> int:
        """Knapsack 'value' = how much we gain by loading this parcel now.
        Higher priority and tighter deadlines -> higher value.
        value = 10*priority + (24 - deadline), never below 1.
        """
        return max(1, int(10 * self.priority + (24 - self.deadline)))
