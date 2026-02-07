from collections import defaultdict, deque


def calculate_priority(sub):
    difficulty_map = {"Easy": 1, "Medium": 2, "Hard": 3}
    weakness_map = {"Low": 1, "Medium": 2, "High": 3}

    urgency = max(1, 10 - sub["deadline"])

    return (
        difficulty_map[sub["difficulty"]] * 0.4 +
        weakness_map[sub["weakness"]] * 0.4 +
        urgency * 0.2
    )


def prerequisite_order(subjects):
    graph = defaultdict(list)
    indegree = defaultdict(int)

    names = [s["name"] for s in subjects]

    for s in names:
        indegree[s] = 0

    for sub in subjects:
        prereq = sub.get("prerequisite")
        if prereq and prereq != "None":
            graph[prereq].append(sub["name"])
            indegree[sub["name"]] += 1

    q = deque([s for s in names if indegree[s] == 0])
    order = []

    while q:
        node = q.popleft()
        order.append(node)
        for nxt in graph[node]:
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                q.append(nxt)

    return order


def generate_week_plan(subjects):
    for sub in subjects:
        sub["priority"] = calculate_priority(sub)

    order = prerequisite_order(subjects)

    subjects_sorted = sorted(subjects, key=lambda x: -x["priority"])

    days = ["Monday", "Tue", "Wed", "Thu", "Fri", "Sat"]
    schedule = {}

    for day in days:
        daily = []
        load = 0

        for sub in subjects_sorted:
            if load >= 6:
                break

            hrs = 2 if sub["difficulty"] == "Hard" else 1
            daily.append((sub["name"], hrs))
            load += hrs

            # Spaced repetition block
            daily.append((f"{sub['name']} Revision", 0.5))

        schedule[day] = daily

    return schedule


def build_dependency_edges(subjects):
    edges = []
    for sub in subjects:
        prereq = sub.get("prerequisite")
        if prereq and prereq != "None":
            edges.append((prereq, sub["name"]))
    return edges


def get_ai_insight(subject):
    return f"""
    ✅ {subject} is prioritized due to:
    - Deadline urgency
    - High weakness rating
    - Cognitive load balancing
    - Revision reinforcement
    """
