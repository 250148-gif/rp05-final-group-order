"""Command-line interface for the group order rules."""

import argparse

from rules import can_create, order_status, person_share


def build_parser() -> argparse.ArgumentParser:
    """Build the command-line parser."""
    parser = argparse.ArgumentParser(
        description="Check shared online-store order rules. Amounts are in SAR."
    )
    commands = parser.add_subparsers(dest="command", required=True)

    create = commands.add_parser(
        "can-create", help="check whether a group order is allowed"
    )
    create.add_argument("--people", type=int, required=True, help="number of members")
    create.add_argument("--total", type=int, required=True, help="order total in SAR")

    share = commands.add_parser("share", help="calculate one member's share")
    share.add_argument(
        "--items", type=int, required=True, help="member's item total in SAR"
    )
    share.add_argument(
        "--delivery", type=int, required=True, help="delivery cost in SAR"
    )
    share.add_argument("--people", type=int, required=True, help="number of members")

    status = commands.add_parser(
        "status", help="check order status after a member leaves"
    )
    status.add_argument(
        "--total", type=int, required=True, help="remaining order total in SAR"
    )

    return parser


def main(argv: list[str] | None = None) -> int:
    """Run a group-order command and return its process exit code."""
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "can-create":
        result = can_create(args.people, args.total)
        print("Allowed" if result else "Not allowed")
    elif args.command == "share":
        try:
            amount = person_share(args.items, args.delivery, args.people)
        except ValueError as error:
            parser.error(str(error))
        print(f"{amount:.2f} SAR")
    else:
        print(order_status(args.total))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
