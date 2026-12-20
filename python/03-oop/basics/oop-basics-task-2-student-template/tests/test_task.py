def test_readme_example(task):
    persons = [task.Teacher("Mr.Snape", 40, 3000), task.Student("Harry", 16, 75)]
    assert [p.show() for p in persons] == [
        "Name: Mr.Snape, Age: 40, Salary: 3000",
        "Name: Harry, Age: 16, Grades: 75",
    ]


def test_inheritance(task):
    assert issubclass(task.Teacher, task.SchoolMember)
    assert issubclass(task.Student, task.SchoolMember)


def test_attributes(task):
    t = task.Teacher("A", 30, 100)
    s = task.Student("B", 10, 90)
    assert (t.name, t.age, t.salary) == ("A", 30, 100)
    assert (s.name, s.age, s.grades) == ("B", 10, 90)
