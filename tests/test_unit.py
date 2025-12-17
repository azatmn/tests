import pytest
from tasks import discriminant, solution, vote, build_courses_list, find_namesakes


@pytest.mark.parametrize(
    "a,b,c,expected_d",
    [
        (1, 8, 15, 4),
        (1, -13, 12, 121),
        (-4, 28, -49, 0),
        (1, 1, 1, -3),
    ],
)
def test_discriminant(a, b, c, expected_d):
    assert discriminant(a, b, c) == expected_d


@pytest.mark.parametrize(
    "a,b,c,expected_roots",
    [
        (1, 8, 15, [-3.0, -5.0]),   # x=-3, -5 (в отсортированном по убыванию виде это -3,-5)
        (1, -13, 12, [12.0, 1.0]),  # x=12, 1
        (-4, 28, -49, [3.5]),       # один корень
        (1, 1, 1, []),              # корней нет
    ],
)
def test_solution_roots(a, b, c, expected_roots):
    assert solution(a, b, c) == expected_roots


@pytest.mark.parametrize(
    "votes_list,expected",
    [
        ([1, 1, 1, 2, 3], 1),
        ([1, 2, 3, 2, 2], 2),
    ],
)
def test_vote_basic(votes_list, expected):
    assert vote(votes_list) == expected


def test_namesakes_output_contains_expected_people():
    courses = [
        "Java-разработчик с нуля",
        "Fullstack-разработчик на Python",
        "Python-разработчик с нуля",
        "Frontend-разработчик с нуля",
    ]
    mentors = [
        ["Филипп Воронов", "Анна Юшина", "Иван Бочаров", "Иван Маркитан"],
        ["Александр Бардин", "Александр Иванов", "Евгений Шек"],
        ["Александр Ульянцев", "Александр Бардин", "Олег Булыгин", "Олег Булыгин"],
        ["Денис Ежков", "Денис Ежков", "Николай Лопин"],
    ]
    durations = [14, 20, 12, 20]

    courses_list = build_courses_list(courses, mentors, durations)
    res = find_namesakes(courses_list)

    # проверяем, что строки формируются
    assert len(res) == 4
    assert "На курсе" in res[0]

    # точечные проверки, что тёзки реально попали
    assert "Иван Бочаров" in res[0] and "Иван Маркитан" in res[0]
    assert "Александр Бардин" in res[1] and "Александр Иванов" in res[1]
    assert "Олег Булыгин" in res[2]
    assert "Денис Ежков" in res[3]