class Fibonacci:
    def __init__(self, steps):
        self._steps = steps           # liczba wyrazów do wygenerowania
        self._counter = 0             # do liczenia kroków
        self._first = 0               # pierwszy wyraz
        self._second = 1              # drugi wyraz
#Zwraca obiekt
    def __iter__(self):
        return self

    def __next__(self):
#Zwraca kolejny obiekt lub stop iteracji
        if self._counter >= self._steps:
            raise StopIteration
        result = self._first
        self._first, self._second = self._second, self._first + self._second
        self._counter += 1
        return result


for liczba in Fibonacci(10):
    print(liczba)
