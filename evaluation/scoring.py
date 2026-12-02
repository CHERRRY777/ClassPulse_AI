
from evaluation.rubric import RUBRIC, FINAL_CATEGORIES


def calculate_score(dimension_scores):
    """
    Calculate weighted classroom quality score.

    Score range:
        0 = Insufficient evidence
        1 = Very poor
        2 = Below average
        3 = Satisfactory
        4 = Good
        5 = Excellent

    Only dimensions with sufficient evidence
    are included in the weighted score.
    """

    weighted_total = 0
    available_weight = 0
    dimension_results = {}

    # Validate and calculate dimension scores
    for dimension, details in RUBRIC.items():

        score = dimension_scores.get(dimension, 0)

        # Validate score
        if (
            isinstance(score, bool)
            or not isinstance(score, (int, float))
            or not 0 <= score <= 5
        ):
            raise ValueError(
                f"Invalid score for {dimension}: {score}"
            )

        weight = details["weight"]

        if (
            isinstance(weight, bool)
            or not isinstance(weight, (int, float))
            or weight < 0
        ):
            raise ValueError(
                f"Invalid weight for {dimension}: {weight}"
            )

        # Insufficient evidence
        if score == 0:

            dimension_results[dimension] = {
                "score": 0,
                "status": "Not enough evidence"
            }

            continue

        # Calculate weighted contribution
        weighted_total += (score / 5) * weight
        available_weight += weight

        dimension_results[dimension] = {
            "score": score,
            "status": "Evaluated"
        }

    # No available evidence
    if available_weight == 0:

        return {
            "overall_score": None,
            "category": "Insufficient evidence",
            "dimensions": dimension_results
        }

    # Calculate normalized overall score
    overall_score = round(
        (weighted_total / available_weight) * 100,
        2
    )

    # Determine classroom category
    category = "Insufficient evidence"

    for label, (minimum, maximum) in FINAL_CATEGORIES.items():

        if minimum <= overall_score <= maximum:
            category = label
            break

    return {
        "overall_score": overall_score,
        "category": category,
        "dimensions": dimension_results
    }

