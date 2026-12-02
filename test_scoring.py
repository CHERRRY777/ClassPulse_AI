
from evaluation.scoring import calculate_score

scores = {
    "teaching_clarity": 4,
    "class_structure": 3,
    "audio_communication": 4,
    "teaching_materials": 5,
    "observable_interaction": 0
}

result = calculate_score(scores)

print("Classroom Evaluation:")
print(result)
