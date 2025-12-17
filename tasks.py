import math

def discriminant(a, b, c):
    return b ** 2 - 4 * a * c

def solution(a, b, c):
    d = discriminant(a, b, c)

    if d < 0:
        return []

    if d == 0:
        return [-b / (2 * a)]

    sqrt_d = math.sqrt(d)
    x1 = (-b + sqrt_d) / (2 * a)
    x2 = (-b - sqrt_d) / (2 * a)
    return sorted([x1, x2], reverse=True)

def vote(votes):
    mn = set()
    for i in votes:
        mn.add(i)

    best_count = 0
    a = None
    for i in mn:
        cnt = votes.count(i)
        if cnt > best_count:
            best_count = cnt
            a = i
    return a

def find_namesakes(courses_list):
    results = []
    for course in courses_list:
        unique_names = set()
        names = []
        for full in course["mentors"]:
            first = full.split()[0]
            unique_names.add(first)
            names.append(first)

        unique_names = sorted(unique_names)

        a = []
        for name in unique_names:
            if names.count(name) > 1:
                for full in course["mentors"]:
                    # как в твоём коде: проверка "имя in ФИ"
                    if name in full:
                        a.append(full)

        a = sorted(a)
        results.append(f"На курсе {course['title']} есть тёзки: {', '.join(a)}")
    return results

def build_courses_list(courses, mentors, durations):
    courses_list = []
    for course, mentor, duration in zip(courses, mentors, durations):
        courses_list.append({"title": course, "mentors": mentor, "duration": duration})
    return courses_list