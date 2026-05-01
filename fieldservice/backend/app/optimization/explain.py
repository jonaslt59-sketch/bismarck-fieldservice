from .plan_types import Plan


def explain_assignment(plan: Plan, lamb):
    explanations = []
    for route in plan.routes.values():
        for ass in route.assignments:
            explanations.append(
                {
                    "visit_id": ass.visit_id,
                    "chosen": ass.technician_id,
                    "deltaC": {"travel": 0.0, "win_viol": 0.0, "overtime": 0.0, "reshuffle": 0.0, "contrib_margin": 0.0},
                    "alternatives": [],
                }
            )
    return explanations
