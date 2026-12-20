from functools import wraps

def validate(fn=None):

    @wraps(fn)
    def wrapper(*args, **kwargs):
        all_args = list(args) + list(kwargs.values())
        for val in all_args:
            if not isinstance(val, int) or not (0 <= val <= 256):
                return "Function call is not valid!"
        return fn(*args, **kwargs)
    return wrapper

@validate
def set_pixel(x: int, y: int, z: int) -> str:
    return "Pixel created!"

