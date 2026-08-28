"""Matching SLM: within-colour feasibility checks (the "can", not the "should").

Checks, per colour:
  - dependency feasibility: downstream-consuming tasks cannot run in parallel
  - agent availability: enough agents with the required skill for parallel execution
  - performance feasibility: a single agent that dominates alternatives forces serial/single-agent execution

Tasks whose skills span more than one colour are sent back to the Decomposer
(up to max_retries); if still unresolved, they are flagged for multi-agent
collaboration and handled by the Scheduling SLM.
"""


class MatchingSLM:
    def match(self, tasks_by_colour, agents_by_colour):
        raise NotImplementedError
