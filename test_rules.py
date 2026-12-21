import pytest

from rules import can_create, order_status, person_share

# ------------------------------------------------------------
# YOUR TEST CASES
# Each line is one test case (see 2.2 in the workbook).
# Write the inputs, then the expected result, then # and the case ID.
# Add TC1-TC2 to LIMIT_CASES and TC3-TC4 to SPECIAL_CASES.
# ------------------------------------------------------------

# can_create(people, total_sar)  ->  True or False
LIMIT_CASES = [
    (3, 150, True),  # example: normal order
    (6, 150, True),  # TC1
    (7, 150, False),  # TC2
    (1, 100, False),  # below the minimum number of people
    (2, 99, False),  # below the minimum order amount
    (2, 100, True),  # exactly at both minimums
]

# order_status(total_sar)  ->  "ready" or "on_hold"
SPECIAL_CASES = [
    (150, "ready"),  # example: total well above the minimum
    (99, "on_hold"),  # TC3
    (100, "ready"),  # TC4
    (101, "ready"),  # just above the minimum
]

# person_share(items_sar, delivery_sar, people) -> amount paid by one person
SHARE_CASES = [
    (60, 12, 3, 64.0),
    (75, 15, 2, 82.5),
    (0, 0, 2, 0.0),
    (1, 1, 8, 1.13),  # half-up rounding to the nearest halala
]


# Don't change anything below this line.


@pytest.mark.parametrize("people, total_sar, expected", LIMIT_CASES)
def test_limits(people: int, total_sar: int, expected: bool) -> None:
    # Arrange: the values come from one line in the list above
    # Act
    result = can_create(people, total_sar)
    # Assert
    assert result is expected


@pytest.mark.parametrize("total_sar, expected", SPECIAL_CASES)
def test_special_rule(total_sar: int, expected: str) -> None:
    # Arrange: the values come from one line in the list above
    # Act
    result = order_status(total_sar)
    # Assert
    assert result == expected


@pytest.mark.parametrize("items_sar, delivery_sar, people, expected", SHARE_CASES)
def test_person_share(
    items_sar: int, delivery_sar: int, people: int, expected: float
) -> None:
    result = person_share(items_sar, delivery_sar, people)
    assert result == pytest.approx(expected)


@pytest.mark.parametrize(
    "items_sar, delivery_sar, people",
    [
        (10, 5, 0),
        (10, 5, -1),
        (-1, 5, 2),
        (10, -5, 2),
    ],
)
def test_person_share_rejects_invalid_values(
    items_sar: int, delivery_sar: int, people: int
) -> None:
    with pytest.raises(ValueError):
        person_share(items_sar, delivery_sar, people)
