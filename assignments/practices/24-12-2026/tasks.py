#1
def count_digits(number):
    return len(str(abs(number))) #Проввсяк випадок модуль додав, якщо буде від'ємне число


sample_number = -12345
print(f"#1: {count_digits(sample_number)}")


#2
user_sentence = input("#2 Введіть рядок: ")
cleaned_words = user_sentence.replace(",", "").replace(".", "").lower().split()
word_frequencies = {}

for current_word in cleaned_words:
    word_frequencies[current_word] = word_frequencies.get(current_word, 0) + 1

for word_key, word_count in word_frequencies.items():
    print(f"{word_key}: {word_count}")


#3
int_numbers = [1, 2, 3, 4, 5, 6, 7, 8]
even_numbers = list(filter(lambda n: n % 2 == 0, int_numbers))
even_squares = list(map(lambda n: n ** 2, even_numbers))
print(f"#3: {even_squares}")


#4
student_grades = {
    "Олена": [9, 10, 11],
    "Максим": [8, 9, 10],
    "Лев": [11, 12, 12],
}

print("#4:") # Трохи не зрозумів про другий пункт цього завдання, повинго бути за середньою оцінкою або взагалі? В мене просто другий варіант
for student_name, grades_list in student_grades.items():
    average_grade = sum(grades_list) / len(grades_list)
    print(f" {student_name}: середній бал = {average_grade}")

top_student = max(student_grades, key=lambda name: max(student_grades[name]))
print(f"  Студент з максимальною оцінкою: {top_student} ({max(student_grades[top_student])})")


#5
def count_characters(text):
    return {ch: text.count(ch) for ch in text}


sample_text = "hello world"
print(f"#5: {count_characters(sample_text)}")


#6
mixed_tuple = ("hello", 10, "world", 3.14, "python", 42)


def extract_numbers(items):
    return tuple(item for item in items if type(item) in (int, float))


print(f"#6: {extract_numbers(mixed_tuple)}")


#7
def sort_strings_by_length(strings):
    return sorted(strings, key=len)


words_to_sort = ["python", "web", "fastapi", "hi", "django"]
print(f"#7: {sort_strings_by_length(words_to_sort)}")


#8
employees_data = {
    "Олександр": {"position": "Backend Developer", "salary": 3200},
    "Марія": {"position": "QA Engineer", "salary": 2100},
    "Дмитро": {"position": "Team Lead", "salary": 4500},
}


def sort_employees_by_salary(employees):
    return dict(sorted(employees.items(), key=lambda item: item[1]["salary"]))


print(f"#8: {sort_employees_by_salary(employees_data)}")


#9
get_max_of_two = lambda first, second: first if first > second else second
print(f"#9: {get_max_of_two(15, 27)}")


#10
def get_unique_elements(items):
    return set(items) # ну це якщо прям взагалі не мучатися над написанням самого алгоритму)


items_with_duplicates = [1, 2, 2, 3, 4, 4, 5]
print(f"#10: {get_unique_elements(items_with_duplicates)}")


#11
squares_dict = {num: num ** 2 for num in range(1, 11)}


def sum_dict_values(mapping):
    return sum(mapping.values())


print(f"#11: {sum_dict_values(squares_dict)}")


#12
def filter_even_gt_ten(numbers):
    return [num for num in numbers if num > 10 and num % 2 == 0]


numbers_for_filter = [4, 10, 12, 15, 18, 7, 22]
print(f"#12: {filter_even_gt_ten(numbers_for_filter)}")


#13
numbers_tuple = (5, 10, 15, 20, 25)
def sum_tuple_numbers(values):
    return sum(values)
print(f"#13: {sum_tuple_numbers(numbers_tuple)}")

#14
is_positive = lambda num: num > 0
print(f"#14: {is_positive(7)}, {is_positive(-3)}")

#15
people_ages = {
    "Анна": 19,
    "Богдан": 25,
    "Віктор": 31,
    "Дарина": 22,
}
def get_people_older_than(min_age, people=people_ages):
    return [person_name for person_name, person_age in people.items() if person_age > min_age]
print(f"#15: {get_people_older_than(23)}")

#16
range_tuple = (14, 3, 29, 8, 42, 1)
def find_min_and_max(values):
    return min(values), max(values)
min_tuple_val, max_tuple_val = find_min_and_max(range_tuple)
print(f"#16: min = {min_tuple_val}, max = {max_tuple_val}")

#17
divisible_source = [1, 3, 5, 6, 9, 10, 12, 14, 15]
divisible_by_three = list(filter(lambda num: num % 3 == 0, divisible_source))
print(f"#17: {divisible_by_three}")


#18
def string_to_indexed_tuples(text):
    return [(ch, idx) for idx, ch in enumerate(text)]


indexed_text = "Python"
print(f"#18: {string_to_indexed_tuples(indexed_text)}")


#19
def generate_multiples_of_3_or_5(limit):
    return (num for num in range(1, limit + 1) if num % 3 == 0 or num % 5 == 0)


print(f"#19: {list(generate_multiples_of_3_or_5(20))}")


#20
def limit_calls(func, max_calls):
    calls = [0]

    def wrapper(value):
        if calls[0] >= max_calls:
            return f"Ліміт викликів ({max_calls}) перевищено"
        calls[0] += 1
        return func(value)

    return wrapper


def say_hello(user_name):
    return f"Привіт, {user_name}!"


limited_hello = limit_calls(say_hello, 2)
print(f"#20: {limited_hello('Олег')} | {limited_hello('Анна')} | {limited_hello('Іван')}")


#21
def make_membership_checker(allowed_numbers):
    return lambda target: target in allowed_numbers


is_in_allowed_list = make_membership_checker([2, 4, 6, 8, 10])
print(f"#21: {is_in_allowed_list(6)}, {is_in_allowed_list(7)}")


#22
def make_formatter(template):
    return lambda value: template.format(value)


format_greeting = make_formatter("Привіт, {}!")
print(f"#22: {format_greeting('Олег')}")
