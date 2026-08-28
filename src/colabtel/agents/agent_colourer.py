"""Agent Colourer: assigns each agent to the colour(s) matching its skill vector(s).

Multi-skill agents belong to multiple colours, forming the bridges that link
otherwise-separate colour groups (see Thrust 3, communication routing).
"""


class AgentColourer:
    def colour(self, agents):
        raise NotImplementedError
