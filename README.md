# Group Order Split

## About

Group Order Split checks the order rules, delivery split, and order status for students who organize shared online store orders.

## How to use it

1. Enter the number of people (2 to 6) and the total amount (at least 100 SAR) in `can_create` to check whether a new group order is allowed.

2. Use `person_share` with one student's item total, the delivery cost, and the number of people to calculate what that student pays.

3. If a member leaves the order, call `order_status` with the new total to see whether the order is `"ready"` or `"on_hold"`.

## How to add a change

1. Open an issue and create your own branch from `main` using your name (for example, `feature-yourname`).

2. Make your changes on your branch with clear commit messages, then open a pull request to `main` using the repository template.

3. Ask a teammate to review and approve your pull request before they merge it; never merge your own pull request.

## Team

- **Ali Al-Oraini** — Product Owner

- **Mohammed Al-Abdullah** — Software Developer

- **Mohammed Al-Abdullah** — QA Tester

- **Abdullah Al-Nazar** — QA Engineer
