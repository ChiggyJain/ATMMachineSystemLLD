# ATM Machine Amount Withdrawal System (LLD)

A Python-based **Low Level Design (LLD)** implementation of an ATM cash withdrawal flow, designed for interview discussion.

This project models a realistic ATM transaction lifecycle:

1. Card insertion
2. PIN authentication
3. Option selection (withdrawal)
4. Cash dispense using available denominations
5. Card ejection and machine reset

## Why This Is Good for LLD Interviews

This implementation demonstrates commonly expected interview patterns:

- **State Pattern** to model ATM behavior by machine state
- **Chain of Responsibility** to dispense notes by denomination
- **Factory Pattern** to resolve state object from persisted ATM status
- **Repository Layer** for ATM persistence abstraction (in-memory)

It is intentionally compact and focused on the withdrawal use-case, which is often asked in minimal LLD rounds.

## Tech Stack

- Python 3.x
- Object-Oriented Design
- In-memory storage (no database)

## Project Structure

- `main.py`: Entire implementation (entities, states, dispenser chain, repository, demo runner)
- `README.md`: Project documentation

## Core Domain Objects

- **Account**: Stores account number and account balance
- **Card**: Stores card number and linked account object
- **ATM**: Stores ATM id, note counts (`2000`, `500`, `100`), total cash, and status
- **ATMRepository**: CRUD-like operations for ATM objects
- **ATMMachine**: Orchestrates user actions and delegates to current ATM state

## ATM States (State Pattern)

Implemented through `ATMState` interface and concrete classes:

- `IdleState`
- `CardInsertedState`
- `AuthenticatedState`
- `DispenseCashState`

### State Transition Flow

`IDLE -> CARD_INSERTED -> AUTHENTICATED -> DISPENSE_CASH -> IDLE`

Each state controls what operations are valid and what message/transition should happen next.

## Cash Dispensing (Chain of Responsibility)

Dispensing chain order:

`TwoThousandDispenser -> FiveHunderedDispenser -> OneHunderedDispenser`

For a requested amount:

- Each handler attempts to use as many notes of its denomination as possible (bounded by availability).
- Remaining amount is forwarded to the next handler.
- `canDispense(...)` checks if full amount can be composed before actual deduction.
- `dispense(...)` updates note counts in ATM.

This design keeps denomination rules extensible and interview-friendly.

## Main Validation Rules in Withdrawal

Inside `DispenseCashState.dispenseCash(amount)`:

- Reject if ATM total cash is less than requested amount.
- Reject if account balance is less than requested amount.
- Reject if denomination composition is not possible with current note counts.
- On success:
  - Notes are dispensed via chain
  - ATM total balance is reduced
  - Account balance is reduced
  - Card is ejected
  - State goes back to `IDLE`

## How to Run

From project root:

```bash
python3 main.py
```

## Sample Output

```text
Card-No: CardNo11 inserted into ATM-ID: ATM2 machine
Pin entered is correct and authenticated
Option selected: withdrawal
Dispensed 1 notes of 500
Dispensed 1 notes of 100
Cash dispensed: 600
Card ejected from ATM-ID: ATM2 machine
```

## Interview Talking Points

Use this project to explain:

1. Why state-specific behavior should not be handled with a single large `if-else` block.
2. Why denomination logic belongs in a chain and not inside ATM machine core logic.
3. How adding a new denomination (e.g., `200`) only requires a new dispenser and chain wiring.
4. Separation of concerns:
   - Machine orchestration (`ATMMachine`)
   - Storage (`ATMRepository`)
   - Business transitions (`ATMState` classes)
   - Dispense algorithm (`CashDispenser` chain)

## Known Simplifications (Intentional for Interview Scope)

- PIN is hardcoded as `1234`.
- Storage is in-memory only.
- `main.py` contains all classes in one file (kept simple for discussion).
- Only withdrawal journey is modeled.

## Suggested Next Enhancements

- Add `Check Balance`, `Mini Statement`, and `Deposit` options.
- Add transaction records with UUID + timestamp.
- Split into modules (`entities/`, `states/`, `dispenser/`, `repository/`, `service/`).
- Add unit tests for state transitions and denomination edge cases.
- Replace hardcoded PIN logic with per-card secure credential verification.

---

If you are presenting this in an interview, start with the state machine and dispenser chain first; that usually covers the highest-signal design discussion quickly.
