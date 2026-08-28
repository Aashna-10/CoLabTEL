"""End-to-end orchestration of the CoLabTEL workflow: decomposition -> colouring -> matching -> scheduling.

Implements the retry loop back to the Decomposer for tasks whose required
skills span more than one colour, bounded by configs/pipeline.yaml:max_retries,
falling through to multi-agent collaboration handling in the Scheduling SLM
once the limit is reached.
"""


class Pipeline:
    def __init__(self, decomposer, task_analyser, task_colourer, matcher, scheduler, agent_pool):
        self.decomposer = decomposer
        self.task_analyser = task_analyser
        self.task_colourer = task_colourer
        self.matcher = matcher
        self.scheduler = scheduler
        self.agent_pool = agent_pool

    def run(self, user_query):
        raise NotImplementedError
