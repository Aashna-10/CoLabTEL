"""Decomposer SLM: splits an incoming user query into atomic tasks.

Also re-invoked on tasks that the Matching SLM finds spanning more than one
colour, up to configs/pipeline.yaml:max_retries.
"""


class Decomposer:
    def decompose(self, user_query):
        raise NotImplementedError

    def redecompose(self, task):
        raise NotImplementedError
