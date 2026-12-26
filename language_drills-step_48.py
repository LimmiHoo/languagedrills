# === Stage 48: Оценка уровня ===
# Project: LanguageDrills
def score_knowledge(correct_ratio, grade_thresholds):
    """
    Assess knowledge level based on the proportion of correct answers.

    Args:
        correct_ratio (float): fraction of correct answers in [0, 1].
        grade_thresholds (list): ascending boundaries that define levels.

    Returns:
        str: the knowledge level index corresponding to the ratio.
    """
    if not grade_thresholds:
        raise ValueError("grade_thresholds must be a non-empty list")

    if not (0.0 <= correct_ratio <= 1.0):
        raise ValueError("correct_ratio must be within [0, 1]")

    for threshold in grade_thresholds:
        if threshold <= correct_ratio:
            return threshold
    return grade_thresholds[-1]


DEFAULT_LEVELS = [0.0, 0.25, 0.5, 0.75, 1.0]
DEFAULT_LEVEL_NAMES = [
    "beginner",
    "elementary",
    "intermediate",
    "advanced",
    "master",
]


def assess_knowledge(correct_count, total_count, thresholds=None):
    """
    Evaluate a learner's knowledge level from raw correct/total answers.

    Args:
        correct_count (int): number of correct answers.
        total_count (int): total number of attempts.
        thresholds (list): optional custom level boundaries.

    Returns:
        tuple: (level_index, level_name, correct_ratio)
    """
    if total_count < 0:
        raise ValueError("total_count must be non-negative")

    if total_count == 0:
        return 0, DEFAULT_LEVEL_NAMES[0], 0.0

    ratio = correct_count / total_count
    level_index = score_knowledge(ratio, thresholds or DEFAULT_LEVELS)
    level_name = DEFAULT_LEVEL_NAMES[level_index]
    return level_index, level_name, ratio


def compute_progress(correct_count, total_count):
    """
    Compute the progress metric used for knowledge assessment.

    Args:
        correct_count (int): number of correct answers.
        total_count (int): total number of attempts.

    Returns:
        float: ratio of correct answers, or 0.0 when total is zero.
    """
    if total_count == 0:
        return 0.0
    return correct_count / total_count


if __name__ == "__main__":
    demo = assess_knowledge(3, 4)
    print("Level index :", demo[0])
    print("Level name  :", demo[1])
    print("Correct ratio:", round(demo[2], 4))
