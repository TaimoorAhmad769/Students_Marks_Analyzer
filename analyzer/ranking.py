import numpy as np


def find_top_student(total_marks):
    return np.argmax(total_marks)


def get_ranking(total_marks):
    return np.argsort(total_marks)[::-1]