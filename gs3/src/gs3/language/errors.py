class GS3Error(Exception): pass
class GS3SyntaxError(GS3Error): pass
class GS3TypeError(GS3Error): pass
class GS3RuntimeError(GS3Error): pass