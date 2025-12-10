"""
Author: Montavius Spratley Burford
Course: CSC 223
Assignment: M6 - Maps and Hash Tables

This file defines the ScheduleItem dataclass.
Each object represents one class from the courses.csv file.
"""

from dataclasses import dataclass

@dataclass
class ScheduleItem:
    # These fields match the columns we care about in the CSV
    subject: str       # e.g. "BIO"
    catalog: str       # e.g. "141"
    section: str       # e.g. "D01"
    component: str     # e.g. "LEC", "LAB", "DED"
    session: str       # e.g. "8W1"
    units: int         # number of credit hours
    tot_enrl: int      # total enrolled
    cap_enrl: int      # max capacity
    instructor: str    # e.g. "Abrahams,Shaheem"

    def get_key(self) -> str:
        """
        Build a unique key for this class.
        I chose Subject_Catalog_Section, like "BIO_141_D01".
        """
        return f"{self.subject}_{self.catalog}_{self.section}"

    def formatted(self) -> str:
        """
        Return a formatted string for printing in a table.
        """
        return (
            f"{self.subject:<7}"
            f"{self.catalog:<9}"
            f"{self.section:<9}"
            f"{self.component:<11}"
            f"{self.session:<9}"
            f"{self.units:>5}"
            f"{self.tot_enrl:>9}"
            f"{self.cap_enrl:>9}  "
            f"{self.instructor}"
        )

    def __str__(self) -> str:
        """
        If we just do print(item), use the formatted version.
        """
        return self.formatted()
