"""The FAIR Data Demo's NHANES Participant 4.5.0 model as OMOP CDM 5.4 rows.

The 4.5.0 model revises 4.3.1 so that an Exceptional Value can stand in place of any value: every component the current
SDCStudio publisher writes differently is a revision with a new identifier. Labels, structure and concept links are
4.3.1's, so the rules are too; the mapping is its own, bound to the 4.5.0 model's schema.
"""
from nhanes_participant_431 import *  # noqa: F401,F403
from nhanes_participant_431 import RULES  # noqa: F401

TITLE = "NHANES Participant 4.5.0 (FAIR Data Demo) to OMOP CDM 5.4"
ID = "nhanes-participant-4.5.0-omop-5.4"
DATE = "2026-12-24"
DESCRIPTION = ("The NHANES Participant 4.5.0 model's values as OMOP CDM 5.4 rows. The concepts are the model's own links "
               "and code bindings, looked up in the user's vocabulary; the mapping says which table and column.")
