from enum import Enum
"""
This module provides Exception, Error Code and Error Message for TDP Application
"""


class ErrorCode(Enum):
    """
    These are Tdp Internal Error Code.
    """
    OK = "PF 2000"
    CREATED = "PF 2010"
    BAD_REQUEST = "PF 4000"
    INPUT_VALIDATION = "PF 4001"
    SESSION_EXPIRED = "PF 4010"
    NOT_FOUND = "PF 4040"


class ErrorMessage(Enum):
    """
    These are Tdp Internal Error Code.
    """
    OK = "Successful"
    CREATED = "Created"
    BAD_REQUEST = "Bad Request"
    INPUT_VALIDATION = "Input Validation"
    SESSION_EXPIRED = "Session Expired"
    NOT_FOUND = "Not Found"
