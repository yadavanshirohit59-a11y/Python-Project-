# Name: Rohit Kumar Gope
# Roll No: Erp-RU-25-11202
# Unit: 2
# Question: 2.3

import math


class NegativeSqrtError(Exception):
    """Raised when square root of a negative number is requested."""


history = []


def calculate(op, a, b=None):
    if op == "add": return a + b
    if op == "sub": return a - b
    if op == "mul": return a * b
    if op == "div": return a / b
    if op == "pow": return math.pow(a, b)
    if op == "sqrt":
        if a < 0:
            raise NegativeSqrtError("Cannot take square root of a negative number")
        return math.sqrt(a)
    if op == "log": return math.log(a) if b is None else math.log(a, b)
    if op == "sin": return math.sin(math.radians(a))
    if op == "cos": return math.cos(math.radians(a))
    if op == "tan": return math.tan(math.radians(a))
    raise ValueError("Unknown operation")


UNARY = {"sqrt", "sin", "cos", "tan"}


def main():
    print("Ops: add sub mul div pow sqrt log sin cos tan | 'quit' to exit (trig in degrees)")
    while True:
        op = input("\nOperation: ").strip().lower()
        if op == "quit":
            break
        status = "OK"
        try:
            a = float(input("First number: "))
            b = None if op in UNARY else (float(input("Second number: ")) if op != "log" else
                (lambda s: float(s) if s else None)(input("Base (blank = natural): ")))
            result = calculate(op, a, b)
        except ValueError as e:
            status = "ValueError"
            print("Error: invalid input or math domain ->", e)
        except ZeroDivisionError:
            status = "ZeroDivisionError"
            print("Error: division by zero")
        except OverflowError:
            status = "OverflowError"
            print("Error: result too large")
        except NegativeSqrtError as e:
            status = "NegativeSqrtError"
            print("Error:", e)
        else:
            print("Result:", result)
            history.append({"op": op, "a": a, "b": b, "result": result})
        finally:
            print(f"[Audit] status={status} | valid calculations so far={len(history)}")
    print("\n--- History ---")
    for h in history:
        print(h)


if __name__ == "__main__":
    main()
