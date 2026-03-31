from __future__ import annotations

EXPENSES = [
    {"name": "Amina", "paid": 24.0},
    {"name": "Jay", "paid": 12.0},
    {"name": "Sam", "paid": 36.0},
]


def calculate_settlements(expenses: list[dict[str, float]]) -> list[str]:
    total_paid = sum(person["paid"] for person in expenses)
    share = total_paid / len(expenses)
    lines = [f"Total paid: ${total_paid:.2f}", f"Fair share: ${share:.2f}", ""]

    for person in expenses:
        balance = person["paid"] - share
        if balance > 0:
            status = f"should receive ${balance:.2f}"
        elif balance < 0:
            status = f"owes ${abs(balance):.2f}"
        else:
            status = "is settled up"
        lines.append(f"{person['name']}: {status}")
    return lines


def main() -> None:
    print("\n".join(calculate_settlements(EXPENSES)))


if __name__ == "__main__":
    main()
