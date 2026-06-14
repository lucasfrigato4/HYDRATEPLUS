import json
import os

from dotenv import load_dotenv

load_dotenv()

FILE = "data.json"

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")

USE_SUPABASE = bool(SUPABASE_URL and SUPABASE_KEY)

if USE_SUPABASE:
    from supabase import create_client

    supabase = create_client(
        SUPABASE_URL,
        SUPABASE_KEY
    )


def load_data():
    if USE_SUPABASE:
        response = (
            supabase.table("hydration")
            .select("*")
            .eq("id", 1)
            .execute()
        )

        return response.data[0]

    if not os.path.exists(FILE):
        return {"goal": 2000, "consumed": 0}

    with open(FILE, "r") as f:
        return json.load(f)


def save_data(data):
    if USE_SUPABASE:
        (
            supabase.table("hydration")
            .update(
                {
                    "goal": data["goal"],
                    "consumed": data["consumed"]
                }
            )
            .eq("id", 1)
            .execute()
        )
        return

    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)