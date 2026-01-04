from exceptions.pathfinder_error import ErrorMessage, ErrorCode


class CustomException(Exception):
    """
    Custom Exception
    """
    def __init__(self, messages: str, code: str):
        """
        Initilize CustomException.
        Parameters:
            messages: Error Message.
            code: Error Code.
        """
        self.messages = messages
        self.code = code


class PathfinderException(Exception):
    """
    Tdp Custom Exception
    """

    def __init__(self, messages: ErrorMessage, code: ErrorCode):
        """
        Initilize TdpException.
        Parameters:
            messages: Message of type TdpErrorMessage
            code: Message of type TdpErrorCode
        """
        self.messages = messages.value
        self.code = code.value


class PathfinderUnauthorizedException(Exception):
    """
    Tdp Custom Exception
    """

    def __init__(self, messages: ErrorMessage, code: ErrorCode):
        """
        Initilize TdpException.
        Parameters:
            messages: Message of type TdpErrorMessage
            code: Message of type TdpErrorCode
        """
        self.messages = messages.value
        self.code = code.value
