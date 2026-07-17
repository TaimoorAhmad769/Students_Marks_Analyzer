import numpy as np


def calculate_subject_average(marks):
    return np.mean(marks, axis=0)


def find_best_subject(subject_average):
    return np.argmax(subject_average)


def find_weakest_subject(subject_average):
    return np.argmin(subject_average)


def subject_highest_marks(marks):
    return np.max(marks, axis=0)


def subject_lowest_marks(marks):
    return np.min(marks, axis=0)