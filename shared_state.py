import threading

class SS:
    def __init__(self):
        self._pe = threading.Event()
        self._se = threading.Event()
        self._pe.set()

    @property
    def ip(self):
        return not self._pe.is_set()

    @property
    def ist(self):
        return self._se.is_set()

    def p(self):
        self._pe.clear()

    def r(self):
        self._pe.set()

    def s(self):
        self._se.set()
        self._pe.set()

    def wfr(self):
        self._pe.wait()

st = SS()