rules = [

    {
        "if": ["fever", "cough"],
        "then": "flu"
    },

    {
        "if": ["flu"],
        "then": "viral_infection"
    },

    {
        "if": ["viral_infection", "headache"],
        "then": "severe_viral_infection"
    }

]