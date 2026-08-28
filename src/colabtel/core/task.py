"""Task representation: atomic unit produced by the Decomposer, carries a skill vector once analysed."""


class Task:
    def __init__(self, task_id, description, skill_vector=None, colour=None, depends_on=None):
        self.task_id = task_id
        self.description = description
        self.skill_vector = skill_vector
        self.colour = colour
        self.depends_on = depends_on or []
