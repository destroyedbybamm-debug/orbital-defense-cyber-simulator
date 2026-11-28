
def calculate_risk(likelihood, impact):
    """Calculate mission cybersecurity risk."""

    score = likelihood * impact

    if score <= 4:
        level = "Low"
    elif score <= 9:
        level = "Moderate"
    elif score <= 16:
        level = "High"
    else:
        level = "Critical"

    return {
        "score": score,
        "level": level
    }


def assess_mitigation(likelihood, impact, mitigation_factor):
    """Estimate risk after applying a security safeguard."""

    adjusted_likelihood = max(
        1,
        likelihood - mitigation_factor
    )

    return calculate_risk(
        adjusted_likelihood,
        impact
    )


if __name__ == "__main__":
    result = calculate_risk(4, 5)

    print("SPACE MISSION RISK ASSESSMENT")
    print("-----------------------------")
    print(f"Risk Score: {result['score']}")
    print(f"Risk Level: {result['level']}")
