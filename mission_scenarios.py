
MISSION_SCENARIOS = [
    {
        "id": 1,
        "system": "Ground Station",
        "threat": "Unauthorized Access",
        "description": "An unauthorized user attempts to access mission communication systems.",
        "likelihood": 4,
        "impact": 5,
        "mitigation": "Multi-factor authentication and access controls",
        "mitigation_factor": 2
    },
    {
        "id": 2,
        "system": "Telemetry Service",
        "threat": "Data Integrity Failure",
        "description": "Mission telemetry data is altered or becomes unreliable.",
        "likelihood": 3,
        "impact": 5,
        "mitigation": "Data validation and integrity monitoring",
        "mitigation_factor": 2
    },
    {
        "id": 3,
        "system": "Mission Database",
        "threat": "Data Exposure",
        "description": "Sensitive mission information is accessed without authorization.",
        "likelihood": 3,
        "impact": 4,
        "mitigation": "Encryption and restricted database permissions",
        "mitigation_factor": 2
    },
    {
        "id": 4,
        "system": "Communication Network",
        "threat": "Service Disruption",
        "description": "A simulated network outage interrupts mission communications.",
        "likelihood": 4,
        "impact": 4,
        "mitigation": "Redundant communication systems",
        "mitigation_factor": 2
    },
    {
        "id": 5,
        "system": "Flight Operations",
        "threat": "Configuration Error",
        "description": "An incorrect system configuration affects mission operations.",
        "likelihood": 2,
        "impact": 5,
        "mitigation": "Configuration reviews and change management",
        "mitigation_factor": 1
    }
]
