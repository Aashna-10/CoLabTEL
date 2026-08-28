"""Scheduling SLM: builds the execution graph and makes the "should" decision.

Uses global information (across all colours), cost, and availability to
decide whether feasible-parallel tasks actually run in parallel or in
series. This decision is trained via reward.py under an RL objective.
Also assigns execution structure for unresolved multi-colour tasks as
multi-agent collaboration.
"""


class SchedulingSLM:
    def schedule(self, match_results, unresolved_multicolour_tasks):
        raise NotImplementedError
