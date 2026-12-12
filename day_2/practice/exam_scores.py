"""Summarise three exam scores and check for a passing average of at least 70."""

physics_score = float(input("Physics score: "))
maths_score = float(input("Maths score: "))
economics_score = float(input("Economics_score: "))

list_of_scores = [physics_score, maths_score, economics_score]

total_score = sum(list_of_scores)
average_score = total_score / len(list_of_scores)
highest_score = max(list_of_scores)
lowest_score = min(list_of_scores)
score_difference = highest_score - lowest_score

rounded_total_score = round(total_score, 2)
rounded_average_score = round(average_score, 2)
rounded_highest_score = round(highest_score, 2)
rounded_lowest_score = round(lowest_score, 2)
rounded_score_difference = round(score_difference, 2)

print("Total Score: ", rounded_total_score)
print("Average score: ", rounded_average_score)
print("Highest score: ", rounded_highest_score)
print("Lowest score: ", rounded_lowest_score)
print("Score difference: ", rounded_score_difference)
print("List of scores in order: ", sorted(list_of_scores))
if average_score >= 70:
    print("Pass")
else:
    print("Fail")
