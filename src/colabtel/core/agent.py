"""SLM agent representation: model handle plus the skill vector(s) assigned by the Agent Analyser."""


class Agent:
    def __init__(self, agent_id, model_ref, skill_vectors=None, colours=None):
        self.agent_id = agent_id
        self.model_ref = model_ref
        self.skill_vectors = skill_vectors or []
        self.colours = colours or []
