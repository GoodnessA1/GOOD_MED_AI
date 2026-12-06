#Answer history -> weak_topic features, difficulty score

def compute_performance_features(answer_history: list) -> dict:
    """
    Input: list of past {topic, correct, response_time, difficulty}
    Output: features for adaptive difficulty decisions
    """

    features = {}
    # TODO: per-topic accuracy rate
    # TODO: trend over last N answers (improving / plateauing)
    # TODO: weakest topics (lowest accuracy, sorted)
    return features