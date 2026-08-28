"""Preference model for MARLHF: learns from human preferences over entire reasoning trajectories, not just final responses."""


class PreferenceModel:
    def score(self, trajectory):
        raise NotImplementedError
