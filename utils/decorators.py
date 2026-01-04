from functools import wraps
from urllib.parse import quote
from typing import List

def url_quote(keys: List[str]):
    def make_quote(func):
        @wraps(func)
        def verification_wrapper(*args, **kwargs):
            for key in kwargs:
                if key in keys:
                    kwargs[key] = quote(kwargs[key])
            return func(*args, **kwargs)
        return verification_wrapper
    return make_quote
