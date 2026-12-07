"""A FizzBuzz implementation with a bug — playground for dsh-superagent."""


def fizzbuzz(n: int) -> list[str]:
    """Return the FizzBuzz sequence from 1 to n inclusive.

    Rules: divisible by 3 -> "Fizz"; by 5 -> "Buzz"; by both -> "FizzBuzz".
    """
    result = []
    for i in range(1, n + 1):
        if i % 3 == 0 and i % 5 == 0:
            result.append("FizzBuzz")
        elif i % 3 == 0:
            result.append("Fizz")
        elif i % 5 == 0:
            result.append("Buzz")
        else:
            result.append(str(i))
    return result
