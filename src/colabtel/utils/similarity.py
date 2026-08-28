"""Similarity utilities used by the Task Colourer and Agent Colourer (cosine similarity by default)."""

import numpy as np


def cosine_similarity(vec_a, vec_b):
    a, b = np.asarray(vec_a), np.asarray(vec_b)
    denom = np.linalg.norm(a) * np.linalg.norm(b)
    return float(np.dot(a, b) / denom) if denom else 0.0
