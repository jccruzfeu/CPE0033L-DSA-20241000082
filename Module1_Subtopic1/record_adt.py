"""
PSEUDOCODE: compute_refined_metric()
1. START
2. IF _data is empty:
       RETURN {"average": 0.0, "maximum": None}
3. SET total = sum of all elements in _data
4. SET count = length of _data
5. COMPUTE average = total / count
6. FIND maximum = largest value in _data
7. RETURN {"average": round(average, 2), "maximum": maximum}
8. END
"""


class LabGearADT:
    def __init__(self, student_id="20241000082", full_name="Cruz, Johann Summer C.", capacity=7):
        # Verified: Stores student identity, fixed capacity N=7, and internal list _data
        self.student_id = student_id
        self.full_name = full_name
        self._capacity = capacity
        self._data = []

    def initialize(self):
        # Verified: Resets _data to an empty list cleanly (definiteness & finiteness)
        self._data = []

    def insert_record(self, value):
        # Verified: Rejects non-numeric values and stops when len(_data) reaches _capacity (overflow finiteness)
        if not isinstance(value, (int, float)) or isinstance(value, bool):
            raise TypeError("Value must be a number (int or float).")
        if len(self._data) < self._capacity:
            self._data.append(value)
            return True
        print(f"Overflow: Maximum capacity ({self._capacity}) reached. Cannot insert {value}.")
        return False

    def compute_refined_metric(self):
        # Verified: Prevents ZeroDivisionError when _data is empty and returns average + maximum
        if not self._data:
            return {"average": 0.0, "maximum": None}
        average_val = sum(self._data) / len(self._data)
        max_val = max(self._data)
        return {"average": round(average_val, 2), "maximum": max_val}

    def display_all(self):
        # Verified: Dynamically computes runtime identity checksum sum(_data) % 97 (Layer 3)
        checksum = sum(self._data) % 97
        print("=== LabGearADT Output ===")
        print(f"Name     : {self.full_name}")
        print(f"ID       : {self.student_id}")
        print(f"Checksum : {checksum}")
        print(f"Items    : {self._data}")