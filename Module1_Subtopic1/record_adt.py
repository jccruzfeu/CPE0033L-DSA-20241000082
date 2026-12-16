"""
PSEUDOCODE: compute_refined_metric()
1. START
2. IF _data is empty:
       RETURN {"average": 0, "maximum": None}
3. SET total = sum of all elements in _data
4. SET count = length of _data
5. COMPUTE average = total / count
6. FIND maximum = largest value in _data
7. RETURN {"average": average, "maximum": maximum}
8. ENDadsaf
"""


class SensorNodeADT:  # Replace with LibraryBookADT, SensorNodeADT, or LabGearADT based on D9 mod 3
    def __init__(self, student_id="202510000", full_name="LAST NAME, FIRST NAME M.I.", capacity=5):
        self.student_id = student_id
        self.full_name = full_name
        self._capacity = capacity  # Replace 5 with your (X mod 5) + 5 value
        self._data = []

    def initialize(self):
        self._data = []

    def insert_record(self, value):
        if len(self._data) < self._capacity:
            self._data.append(value)
        else:
            print("Overflow: Maximum capacity reached.")

    def compute_refined_metric(self):
        # Draft implementation to be refined in Commit 2
        if not self._data:
            return {"average": 0, "maximum": None}
        avg = sum(self._data) / len(self._data)
        return {"average": avg, "maximum": max(self._data)}

    def display_all(self):
        checksum = sum(self._data) % 97
        print(f"Name: {self.full_name} | ID: {self.student_id} | Checksum: {checksum}")
        print("Stored Data:", self._data)