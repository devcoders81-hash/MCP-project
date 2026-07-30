class InvalidPDFException(Exception):
    def __init__(self, message="The provided file is not a valid PDF.",status_code=400,result=True):
        self.message = message
        self.status_code = status_code
        self.result = result
        super().__init__(self.message)


class FileSizeExceededException(Exception):
    def __init__(self, message="The provided file exceeds the maximum allowed size.",status_code=400,result=True):
        self.message = message
        self.status_code = status_code
        self.result = result
        super().__init__(self.message)