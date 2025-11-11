from functools import wraps
from typing import Callable, Any, Dict, Tuple


def memorize(func: Callable) -> Callable:
    @wraps(func)
    def wrapper(*args: Any) -> Any:
        if not hasattr(wrapper, '__cache__'):
            wrapper.__cache__ = {}
        if args not in wrapper.__cache__:
            wrapper.__cache__[args] = func(*args)
        return wrapper.__cache__[args]
    return wrapper


@memorize
def fibonacci(n: int) -> int:
    if n == 1 or n == 0:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


def main() -> None:
    print(fibonacci(5))
    print(fibonacci(10))
    print(fibonacci.__cache__)


if __name__ == '__main__':
    main()
