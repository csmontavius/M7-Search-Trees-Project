"""
Author: Montavius Spratley Burford
Course: CSC 223
Assignment: M7 - Course Schedule with Trees

This file defines the Schedule class.
It stores ScheduleItem objects in a tree-based map (BSTMap or AVLTreeMap)
and provides functions to search the schedule.
"""

import csv
from schedule_item import ScheduleItem
from search_trees import BSTMap, AVLTreeMap  # type: ignore # <-- new import


class Schedule:
    """
    The Schedule class stores all classes from the CSV file.

    Internally it uses a tree-based map:
        key   -> string like "BIO_141_D01"
        value -> ScheduleItem object

    The backend can be either:
        - 'bst' : BSTMap (unbalanced binary search tree)
        - 'avl' : AVLTreeMap (self-balancing AVL tree)
    """

    def __init__(self, backend: str = "bst") -> None:
        """
        Create a Schedule using the chosen backend.

        backend: "bst" for BSTMap, "avl" for AVLTreeMap.
        """
        backend = backend.lower().strip()
        if backend == "bst":
            self._items = BSTMap()
        elif backend == "avl":
            self._items = AVLTreeMap()
        else:
            raise ValueError(f"Unknown backend '{backend}'. Use 'bst' or 'avl'.")

    # ----------------- Core storage functions -----------------

    def add_entry(self, item: ScheduleItem) -> None:
        """
        Add a ScheduleItem to the tree map.
        The key is built from the item itself.
        """
        key = item.get_key()
        # Insert into the underlying tree structure
        self._items.insert(key, item)

    def load_from_csv(self, filename: str) -> None:
        """
        Load schedule data from a CSV file into THIS schedule object.

        This uses csv.DictReader, so the CSV must have headers:
        Subject, Catalog, Section, Component, Session,
        Units, TotEnrl, CapEnrl, Instructor
        """
        with open(filename, encoding="utf-8-sig", newline="") as f:
            reader = csv.DictReader(f)

            for row in reader:
                # Get string values and strip extra spaces
                subject = row["Subject"].strip()
                catalog = row["Catalog"].strip()
                section = row["Section"].strip()
                component = row["Component"].strip()
                session = row["Session"].strip()

                # Convert numeric fields to int
                units = int(row["Units"])
                tot_enrl = int(row["TotEnrl"])
                cap_enrl = int(row["CapEnrl"])

                instructor = row["Instructor"].strip()

                # Create a ScheduleItem object
                item = ScheduleItem(
                    subject=subject,
                    catalog=catalog,
                    section=section,
                    component=component,
                    session=session,
                    units=units,
                    tot_enrl=tot_enrl,
                    cap_enrl=cap_enrl,
                    instructor=instructor
                )

                # Store it in the underlying tree
                self.add_entry(item)

    def _all_items_inorder(self):
        """
        Helper generator: yield all ScheduleItem objects
        by doing an inorder traversal of the tree.

        Assumes the underlying BSTMap/AVLTreeMap provides
        an inorder_items() method that yields (key, value) pairs.
        """
        for key, item in self._items.inorder_items():
            yield item

    def get_height(self) -> int:
        """
        Return the height of the underlying tree.

        Height is defined as the number of edges on the longest
        root-to-leaf path. Empty tree = -1.
        """
        return self._items.height()

    def is_empty(self) -> bool:
        """
        Return True if the schedule has no items.
        (Optional helper; uses tree's len if implemented, or
         checks whether inorder traversal yields anything.)
        """
        # If BSTMap/AVLTreeMap support __len__, you can use that:
        try:
            return len(self._items) == 0
        except TypeError:
            # Fall back to checking first item in traversal
            for _ in self._items.inorder_items():
                return False
            return True

    # ----------------- Printing functions -----------------

    def print_header(self) -> None:
        """
        Print the column headers one time.
        """
        header = (
            f"{'Subject':<7}"
            f"{'Catalog':<9}"
            f"{'Section':<9}"
            f"{'Component':<11}"
            f"{'Session':<9}"
            f"{'Units':>5}"
            f"{'TotEnrl':>9}"
            f"{'CapEnrl':>9}  "
            f"Instructor"
        )
        print(header)
        print("-" * len(header))

    def print_all(self) -> None:
        """
        Print every class in the schedule in inorder (sorted by key).
        """
        if self.is_empty():
            print("No classes loaded.")
            return

        self.print_header()
        for item in self._all_items_inorder():
            print(item.formatted())

    def print_list(self, items) -> None:
        """
        Print a list of ScheduleItem objects (used for search results).
        """
        if not items:
            print("No matching classes found.")
            return

        self.print_header()
        for item in items:
            print(item.formatted())

    # ----------------- Search functions -----------------

    def find_by_subject(self, subject: str):
        """
        Return all classes that match a given subject (ex: 'BIO').
        Uses a list comprehension over an inorder traversal.
        """
        subject = subject.strip().upper()
        return [
            item for item in self._all_items_inorder()
            if item.subject.upper() == subject
        ]

    def find_by_subject_catalog(self, subject: str, catalog: str):
        """
        Return all classes that match both subject and catalog number
        (ex: 'BIO' and '141').
        """
        subject = subject.strip().upper()
        catalog = catalog.strip()
        return [
            item for item in self._all_items_inorder()
            if item.subject.upper() == subject and item.catalog == catalog
        ]

    def find_by_instructor_last_name(self, last_name: str):
        """
        Return all classes taught by an instructor with a given last name.

        The instructor field looks like 'Last,First', so we split on comma.
        """
        last_name = last_name.strip().lower()
        return [
            item for item in self._all_items_inorder()
            if item.instructor.split(",")[0].strip().lower() == last_name
        ]
