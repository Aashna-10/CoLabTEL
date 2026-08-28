"""Learned communication topology and message-passing between agents (GNN / attention-based routing)."""


class CommunicationRouter:
    def route(self, execution_graph, messages):
        raise NotImplementedError
