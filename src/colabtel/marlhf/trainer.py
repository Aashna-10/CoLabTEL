"""Cooperative RL trainer that updates agent-selection, decomposition, and scheduling policies from human preferences."""


class MARLHFTrainer:
    def train_step(self, batch):
        raise NotImplementedError
