import datetime
import json
import os


def log_action(audit_log, action, user, details):
    audit_log.append(
        {
            "timestamp": str(datetime.datetime.now()),
            "action": action,
            "user": user,
            "details": details,
        }
    )


def save_data(
    candidates,
    candidate_id_counter,
    voting_stations,
    station_id_counter,
    polls,
    poll_id_counter,
    positions,
    position_id_counter,
    voters,
    voter_id_counter,
    admins,
    admin_id_counter,
    votes,
    audit_log,
    info,
    error,
):
    data = {
        "candidates": candidates,
        "candidate_id_counter": candidate_id_counter,
        "voting_stations": voting_stations,
        "station_id_counter": station_id_counter,
        "polls": polls,
        "poll_id_counter": poll_id_counter,
        "positions": positions,
        "position_id_counter": position_id_counter,
        "voters": voters,
        "voter_id_counter": voter_id_counter,
        "admins": admins,
        "admin_id_counter": admin_id_counter,
        "votes": votes,
        "audit_log": audit_log,
    }

    try:
        with open("evoting_data.json", "w") as f:
            json.dump(data, f, indent=2)
        info("Data saved successfully")
    except Exception as e:
        error(f"Error saving data: {e}")


def load_data(info, error):
    try:
        if os.path.exists("evoting_data.json"):
            with open("evoting_data.json", "r") as f:
                data = json.load(f)

            return {
                "candidates": {int(k): v for k, v in data.get("candidates", {}).items()},
                "candidate_id_counter": data.get("candidate_id_counter", 1),
                "voting_stations": {int(k): v for k, v in data.get("voting_stations", {}).items()},
                "station_id_counter": data.get("station_id_counter", 1),
                "polls": {int(k): v for k, v in data.get("polls", {}).items()},
                "poll_id_counter": data.get("poll_id_counter", 1),
                "positions": {int(k): v for k, v in data.get("positions", {}).items()},
                "position_id_counter": data.get("position_id_counter", 1),
                "voters": {int(k): v for k, v in data.get("voters", {}).items()},
                "voter_id_counter": data.get("voter_id_counter", 1),
                "admins": {int(k): v for k, v in data.get("admins", {}).items()},
                "admin_id_counter": data.get("admin_id_counter", 1),
                "votes": data.get("votes", []),
                "audit_log": data.get("audit_log", []),
            }

        return None

    except Exception as e:
        error(f"Error loading data: {e}")
        return None