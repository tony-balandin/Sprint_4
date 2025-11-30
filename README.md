# qa_python

# Тесты для BooksCollector

В проекте реализован набор юнит-тестов для класса `BooksCollector` из файла `main.py`.

## Что покрыто тестами

1. **add_new_book**
   - `test_add_new_book_add_two_books` — проверяет добавление двух книг в коллекцию.
   - `test_add_new_book_adds_book_with_empty_genre` — добавленная книга появляется в словаре `books_genre` с пустым жанром.
   - `test_add_new_book_invalid_names_not_added` (с параметризацией) — книги с пустым именем и именем длиной больше 40 символов не добавляются.
   - `test_add_new_book_cannot_add_same_book_twice` — одну и ту же книгу нельзя добавить дважды.

2. **set_book_genre / get_book_genre**
   - `test_set_book_genre_for_existing_book_with_allowed_genre` — корректная установка жанра существующей книге с допустимым жанром.
   - `test_set_book_genre_ignored_for_non_existing_book` — жанр не устанавливается для книги, которой нет в словаре.
   - `test_set_book_genre_ignored_for_not_allowed_genre` — жанр не устанавливается, если он не входит в список `genre`.
   - `test_get_book_genre` косвенно используется во всех тестах, где проверяется установленный жанр.

3. **get_books_with_specific_genre / get_books_genre**
   - `test_get_books_with_specific_genre_returns_only_books_of_that_genre` — метод возвращает только те книги, у которых установлен нужный жанр.
   - `test_get_books_genre_returns_full_dict` — метод возвращает полный словарь книг с их жанрами.

4. **get_books_for_children**
   - `test_get_books_for_children_excludes_age_restricted_genres` — в список детских книг не попадают книги с жанрами из `genre_age_rating` (например, «Ужасы», «Детективы»).

5. **Работа с избранным**
   - `test_add_book_in_favorites_adds_only_existing_book` — в избранное можно добавить только книгу, которая уже есть в `books_genre`.
   - `test_add_book_in_favorites_cannot_add_same_book_twice` — одну книгу нельзя добавить в избранное два раза.
   - `test_delete_book_from_favorites_removes_book_if_it_exists` — книга удаляется из избранного, если она там была.
   - `test_get_list_of_favorites_books_returns_actual_list` — метод возвращает актуальный список избранных книг.

## Запуск тестов

Из корневой директории проекта:

```bash
pytest -vv