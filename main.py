from data.students_data import students, subjects, marks

from analyzer.statistics import (
    calculate_total_marks,
    calculate_average_marks,
    find_highest_mark,
    find_lowest_mark,
    calculate_class_average
)

from analyzer.ranking import (
    find_top_student,
    get_ranking
)

from analyzer.filtering import (
    assign_grade
)

from analyzer.subjects import (
    calculate_subject_average,
    find_best_subject,
    find_weakest_subject
)


total_marks = calculate_total_marks(marks)

average_marks = calculate_average_marks(marks)

class_average = calculate_class_average(marks)


grades = assign_grade(average_marks)


ranking = get_ranking(total_marks)


subject_average = calculate_subject_average(marks)

best_subject_index = find_best_subject(subject_average) 

weakest_subject_index = find_weakest_subject(subject_average)



print("\n========== Student Report ==========\n")


for i in range(len(students)):

    print("Student:", students[i])
    print("Total Marks:", total_marks[i])
    print("Average:", round(average_marks[i],2))
    print("Grade:", grades[i])
    print("-------------------------")


print("\n========== Ranking ==========\n")


for position,index in enumerate(ranking,start=1):

    print(
        position,
        "-",
        students[index],
        "Total:",
        total_marks[index]
    )


print("\n========== Class Statistics ==========\n")

print(
    "Class Average:",
    round(class_average,2)
)


print("\n========== Subject Analysis ==========\n")


for i in range(len(subjects)):

    print(
        subjects[i],
        "Average:",
        round(subject_average[i],2)
    )


print(
    "Best Subject:",
    subjects[best_subject_index]
)

print(
    "Weakest Subject:",
    subjects[weakest_subject_index]
)






















# Reading data from CSV files (real-world approach)
# Saving reports
# Adding visualization using Matplotlib
# Making a small dashboard