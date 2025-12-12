import time
import inspect

def log(fn):
    """
    Decorator that logs:
      - function name
      - positional args with parameter names
      - keyword args
      - execution time (seconds, 2 decimals)
    Appends a line to 'log.txt'.
    """
    def wrapper(*args, **kwargs):
        start = time.time()
        result = fn(*args, **kwargs)
        end = time.time()
        exec_time = end - start

        sig = inspect.signature(fn)
        param_names = [
            name for name, p in sig.parameters.items()
            if p.kind in (inspect.Parameter.POSITIONAL_ONLY,
                          inspect.Parameter.POSITIONAL_OR_KEYWORD)
        ]
        pos_pairs = list(zip(param_names, args))
        args_str = ", ".join(f"{name}={value}" for name, value in pos_pairs)

        kwargs_str = ", ".join(f"{k}={v}" for k, v in kwargs.items())

        log_entry = (
            f"{fn.__name__}; args: {args_str}; kwargs: {kwargs_str}; "
            f"execution time: {exec_time:.2f} sec.\n"
        )

        with open("log.txt", "a") as f:
            f.write(log_entry)

        return result
    return wrapper
