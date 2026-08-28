"""SLM agent pool: registry of available specialized agents, loaded from configs/agents.yaml."""


class AgentPool:
    def __init__(self, agents=None):
        self.agents = agents or []

    def add(self, agent):
        self.agents.append(agent)
