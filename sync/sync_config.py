SYNC_TABLES = [

    {
        "table": "startup_profiles",
        "primary_key": "id",
        "sync_columns": [
            "startup_name",
            "website",
            "about_text",
            "ai_summary",
            "founders",
            "revenue",
            "sector",
            "current_investment",
            "investors",
            "problem_statement",
            "solution",
            "market_share",
            "parent_company",
            "business_model",
            "lead_investors"
        ],
        "conflict_columns": [
            "startup_name"
        ]
    },

    {
        "table": "funding_rounds",
        "primary_key": "id",
        "sync_columns": [
            "startup_name",
            "funding_amount",
            "funding_stage",
            "investors",
            "article_url",
            "article_time",
            "sector"
        ],
        "conflict_columns": [
            "startup_name",
            "funding_stage",
            "funding_amount"
        ]
    },

    {
        "table": "startup_funding_history",
        "primary_key": "id",
        "sync_columns": [
            "startup_name",
            "funding_stage",
            "funding_amount",
            "investors",
            "funding_date",
            "source_url"
        ],
        "conflict_columns": [
            "startup_name",
            "funding_stage",
            "funding_amount"
        ]
    }
]