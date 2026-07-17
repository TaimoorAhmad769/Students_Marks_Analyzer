import numpy as np


def find_passing_students(average_marks):
    return np.where(average_marks >= 70)


def find_failed_students(average_marks):
    return np.where(average_marks < 70)


def find_high_performers(average_marks, score):
    return np.where(average_marks > score)


def assign_grade(average_marks):

    grades = np.empty(
        average_marks.shape,
        dtype="U2"
    )

    grades[np.where(average_marks >= 90)] = "A+"
    grades[np.where((average_marks >= 80) & (average_marks < 90))] = "A"
    grades[np.where((average_marks >= 70) & (average_marks < 80))] = "B"
    grades[np.where((average_marks >= 60) & (average_marks < 70))] = "C"
    grades[np.where(average_marks < 60)] = "F"

    return grades


def grade_count(grades):
    unique, count = np.unique(
        grades,
        return_counts=True
    )

    return dict(zip(unique, count))