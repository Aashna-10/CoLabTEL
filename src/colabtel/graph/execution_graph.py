"""Execution graph: nodes are agents labelled with their assigned subtask, edges are communication pathways."""


class ExecutionGraph:
    def __init__(self):
        self.nodes = {}
        self.edges = []

    def add_node(self, agent, task):
        self.nodes[agent.agent_id] = task

    def add_edge(self, from_agent_id, to_agent_id):
        self.edges.append((from_agent_id, to_agent_id))
