"""The FAIR Data Demo's NHANES Medication 4.5.0 model as OMOP CDM 5.4 rows.

The 4.5.0 model revises 4.3.0 so that an Exceptional Value can stand in place of any value: every component the current
SDCStudio publisher writes differently is a revision with a new identifier. Labels, structure and concept links are
4.3.0's, so the rules are too, with one correction: each prevention reason is a row of its own. 4.3.0's mapping puts
them in one row, so it refuses a record with two. The mapping is its own, bound to the 4.5.0 model's schema.
"""
from common import C, V
from nhanes_medication_430 import *  # noqa: F401,F403
from nhanes_medication_430 import PREVENTION
from nhanes_medication_430 import RULES as _RULES

TITLE = "NHANES Medication 4.5.0 (FAIR Data Demo) to OMOP CDM 5.4"
ID = "nhanes-medication-4.5.0-omop-5.4"
DATE = "2026-12-24"
DESCRIPTION = ("The NHANES Medication 4.5.0 model's values as OMOP CDM 5.4 rows. The concepts are the model's own links and "
               "code bindings, looked up in the user's vocabulary; NHANES's prevention reason codes are not ICD-10-CM and get "
               "no concept.")

RULES = [
    C(PREVENTION[0], "+OBSERVATION"),                                      # one row per prevention reason
    *[r for r in _RULES if not (r.get("within") == PREVENTION and r["to"].startswith("OBSERVATION/"))],
    V("Prevention Reason Code (NHANES)", "observation_source_value", within=PREVENTION),
    V("Code Display Text", "value_as_string", within=PREVENTION),
]
