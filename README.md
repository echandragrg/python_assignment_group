# Restaurant Ordering System (MIS501)

A command-line Python application with user sign-up, sign-in and restaurant ordering, built for MIS501.

**Authors:** Chandra Bahadur Gurung and Chijioke Ifeka (Group 11)

## Features (Assessment 3)

- **Sign up** with name, optional address, phone number, date of birth and password
- **Sign in** using phone number and password, with three attempts
- **Order** dine-in, self pick-up or home delivery from a food and drinks menu
- **Charges:** 15% service charge for dine-in; delivery fee based on distance
- **Statistics:** view orders by type, all orders, and total spent (see Known issues)

## Requirements

Python 3.6 or later. No third-party packages.

## How to run

```bash
python MIS_501_GROUP_11_IFEKA_CHIJIOKE_AND_CHANDRA_GURUNG_ASSESSMENT_3.py
```

## Sign-up rules

| Field | Rule |
|---|---|
| Name | Letters and spaces only |
| Phone | 10 digits, starting with 0; second digit not 0; must be unique |
| Date of birth | `dd/mm/yyyy`; 18 or over, calculated from the year only |
| Password | At least one capital letter, one digit, and `@` or `&` |

## Menu (AUD)

| Food | Price | Drinks | Price |
|---|---|---|---|
| Noodles | 2 | Coffee | 2 |
| Sandwich | 4 | Colddrink | 4 |
| Dumplings | 6 | Shake | 6 |
| Muffins | 8 | | |
| Pasta | 10 | | |
| Pizza | 20 | | |

## Delivery fees

| Distance (whole km) | Fee (AUD) |
|---|---|
| 0–5 | 5 |
| 6–10 | 10 |
| 11–14 | 18 |
| 15 or more | No delivery |

## Project files

| File | Description |
|---|---|
| `..._ASSESSMENT_3.py` | Latest version: class-based, with ordering and statistics |
| `..._ASSESSMENT_2 (1).py` | Earlier version: sign-up, sign-in and password reset |
| `MIS501_M2_Gurung_C_coding_essentials.py` | Chandra's individual Python exercises (nine questions) |
| `..._FLOW_CHART_CHIJIOKE_AND_CHANDRA.png` | Flow chart of the sign-up, sign-in and password reset logic |

## Flow chart

![Flow chart](MIS_501_GROUP_11_FLOW_CHART_CHIJIOKE_AND_CHANDRA.png)

The chart reflects the Assessment 2 flow. It does not cover ordering, and Assessment 3 has no password reset.

## Known issues

- Delivery orders crash with an `IndexError` because the signed-in user is not passed to the ordering class.
- Statistics stay empty: orders are saved in `restaurant`, but statistics are read from a separate `admin` object.
- Decimal distances under 15 km (such as 5.5) are not handled.
- The password rule does not enforce "first letter capital" or "ends with a number", although the error message says so.
- Data is held in memory and lost on exit. Passwords are stored in plain text.
- Menu choices use `eval()`, which can run arbitrary code; `int()` should be used instead.
