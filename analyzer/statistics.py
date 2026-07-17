import numpy as np


def calculate_total_marks(marks):
    return np.sum(marks, axis=1)


def calculate_average_marks(marks):
    return np.mean(marks, axis=1)


def find_highest_mark(marks):
    return np.max(marks)


def find_lowest_mark(marks):
    return np.min(marks)


def calculate_class_average(marks):
    return np.mean(marks)