
datas = [
    {"name": "ali", "score": 4, "reason": "alpha"},
    {"name": "ahamd", "score": 2, "reason": "beta"},
    {"name": "reza", "score": 1, "reason": "delta"},
]


def get_mood_status(score: int):
    if score >= 4:
        status = "good"
    elif score == 3:
        status = "normal"
    else:
        status = "needs attention"

    return status

for data in datas:
    user_status = get_mood_status(data["score"])
    data["status"] = user_status
    print(data["name"], user_status, data)