class  SignalAnalyser:

    """A class for a signal analyser

    A class to represent a signal analyser that processes a chain of signals
    starting from an initial frequency.

    Attributes:
        _current_frequency (int): The current frequency of the analyser.
        _signal_chain (list[int]): The chain of signals to be analysed.
    
    
    """
    def __init__(self,initial_frequency:int, 
                 signal_chain:list[int]=None) -> None:
        """ Initializes the SignalAnalyser with an initial frequency 
            and a signal chain.

        Args:
            initial_frequency (int): The initial frequency of the analyser.
            signal_chain (list[int]): The chain of signals to be analysed.
                Default value of None.If None, initializes with an empty list.
        
        Raises:
            ValueError: If _signal_chain contains non-positive integers.
        """
        self._current_frequency = initial_frequency
        if signal_chain is None:
            self._signal_chain = []
        else:
            for signal in signal_chain:
                if signal <= 0:
                    raise ValueError("Only strictly positive integers allowed")
        self._signal_chain = signal_chain
    

    def get_frequency(self) -> int:
        """Returns the value of the current frequency

        Returns:
            int: The current frequency.
        """

        return self._current_frequency

    def set_frequency(self, frequency:int) -> None:
        """Sets the value of the current frequency
        Args:
            frequency (int): The new frequency value.

        """
        self._current_frequency = frequency

    
    def get_signal_chain(self) -> list[int]:
        """Returns a copy of the signal chain

        Returns:
            list[int]: A copy of the signal chain.
        
        """
        return self._signal_chain.copy()
    
    def add_signal(self, signal:int) -> None:
        """Adds a signal to the end of the signal chain.
        Args:
            signal (int): The signal value to add.
        
        Raises:
            ValueError: If the signal is not a strictly positive integer.

        """
        if signal <= 0:
            raise ValueError("Signal must be strictly positive.")
        self._signal_chain.append(signal)

    def clear_signals(self) -> None:
        """Removes the values from the signal chain."""

        self._signal_chain.clear()
    
    def is_convergence_point(self, value:int) -> bool:
        """Determines if a value is a convergence point.

        Replaces the input value with the sum of squares of its digits until :
        (1) the value reaches 1 which means it is a convergence point OR
        (2) the process enters a cycle that is not ending in 1, which means
        it is not a convergence point.

        Args:
            value (int): The value to check for convergence.

        Returns:
            bool: True if the value is a convergence point, False otherwise.
        
        Raises:
            ValueError: If the value is not a positive integer.
        """
        if value <= 0:
            raise ValueError("Value must be a positive integer.")
        cycle = set()
        while value != 1 and value not in cycle:
            cycle.add(value)
            value = sum(int(digit) ** 2 for digit in str(value))
        return value == 1
    
    def analyse_chain(self) -> int:
        """Determines whether every value in the signal chain is a convergence
        point.

        If the value is a convergence point, the value is added to the
        current frequency, and it is subtracted from it if it is not. 
        The final value of the current frequency is returned after processing 
        all the values in the signal chain.

        Returns:
            int: The final value of the current frequency after analysing
                the signal chain.
        
        """
        for signal in self._signal_chain:
            if self.is_convergence_point(signal):
                self._current_frequency += signal
            else:
                self._current_frequency -= signal
        return self._current_frequency
    
    def find_min_convergence(self,limit:int) -> int:
        """Finds the smallest number greater than or equal to the limit that is
        a convergence point.

        Args:
            limit (int): The lower bound to start searching from.

        Returns:
            int: The smallest convergence point greater than or equal to the limit.

        Raises:
            ValueError: If the limit is not a positive integer.
        
        """
        if limit <= 0:
            raise ValueError("Limit must be a positive integer.")
        while not self.is_convergence_point(limit):
            limit += 1
        return limit

