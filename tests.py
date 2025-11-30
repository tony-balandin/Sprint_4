from main import BooksCollector

# класс TestBooksCollector объединяет набор тестов, которыми мы покрываем наше приложение BooksCollector
# обязательно указывать префикс Test
class TestBooksCollector:

    # пример теста:
    # обязательно указывать префикс test_
    # дальше идет название метода, который тестируем add_new_book_
    # затем, что тестируем add_two_books - добавление двух книг
    def test_add_new_book_add_two_books(self):
        # создаем экземпляр (объект) класса BooksCollector
        collector = BooksCollector()

        # добавляем две книги
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')

        # проверяем, что добавилось именно две
        # словарь books_rating, который нам возвращает метод get_books_rating, имеет длину 2
        assert len(collector.get_books_rating()) == 2
        
    # напиши свои тесты ниже
    # чтобы тесты были независимыми в каждом из них создавай отдельный экземпляр класса BooksCollector()

    # ---------- add_new_book ----------

    def test_add_new_book_adds_book_with_empty_genre(self):
        collector = BooksCollector()

        collector.add_new_book('Гарри Поттер')

        assert 'Гарри Поттер' in collector.get_books_genre()
        # у только что добавленной книги жанр пустой
        assert collector.get_book_genre('Гарри Поттер') == ''

    @pytest.mark.parametrize(
        'name',
        [
            '',            # пустое имя
            'A' * 41       # длина больше 40 символов
        ]
    )
    def test_add_new_book_invalid_names_not_added(self, name):
        collector = BooksCollector()

        collector.add_new_book(name)

        assert name not in collector.get_books_genre()

    def test_add_new_book_cannot_add_same_book_twice(self):
        collector = BooksCollector()

        collector.add_new_book('Гарри Поттер')
        collector.add_new_book('Гарри Поттер')

        # книга должна быть в словаре один раз
        assert len(collector.get_books_genre()) == 1


    # ---------- set_book_genre / get_book_genre ----------

    def test_set_book_genre_for_existing_book_with_allowed_genre(self):
        collector = BooksCollector()

        collector.add_new_book('Гарри Поттер')
        collector.set_book_genre('Гарри Поттер', 'Фантастика')

        assert collector.get_book_genre('Гарри Поттер') == 'Фантастика'

    def test_set_book_genre_ignored_for_non_existing_book(self):
        collector = BooksCollector()

        collector.set_book_genre('Несуществующая книга', 'Фантастика')

        # книги нет в словаре — добавить жанр не должны
        assert collector.get_book_genre('Несуществующая книга') is None

    def test_set_book_genre_ignored_for_not_allowed_genre(self):
        collector = BooksCollector()

        collector.add_new_book('Гарри Поттер')
        collector.set_book_genre('Гарри Поттер', 'Роман')  # такого жанра нет в collector.genre

        # жанр не из допустимых — книга остаётся без жанра
        assert collector.get_book_genre('Гарри Поттер') == ''


    # ---------- get_books_with_specific_genre / get_books_genre ----------

    def test_get_books_with_specific_genre_returns_only_books_of_that_genre(self):
        collector = BooksCollector()

        collector.add_new_book('Книга 1')
        collector.add_new_book('Книга 2')
        collector.add_new_book('Книга 3')

        collector.set_book_genre('Книга 1', 'Фантастика')
        collector.set_book_genre('Книга 2', 'Комедии')
        collector.set_book_genre('Книга 3', 'Фантастика')

        result = collector.get_books_with_specific_genre('Фантастика')

        assert set(result) == {'Книга 1', 'Книга 3'}
        assert 'Книга 2' not in result

    def test_get_books_genre_returns_full_dict(self):
        collector = BooksCollector()

        collector.add_new_book('Книга 1')
        collector.add_new_book('Книга 2')
        collector.set_book_genre('Книга 1', 'Комедии')

        books = collector.get_books_genre()

        assert len(books) == 2
        assert books['Книга 1'] == 'Комедии'
        assert books['Книга 2'] == ''


    # ---------- get_books_for_children ----------

    def test_get_books_for_children_excludes_age_restricted_genres(self):
        collector = BooksCollector()

        collector.add_new_book('Страшилки')
        collector.add_new_book('Шерлок')
        collector.add_new_book('Смешарики')

        collector.set_book_genre('Страшилки', 'Ужасы')        # есть возрастной рейтинг
        collector.set_book_genre('Шерлок', 'Детективы')       # есть возрастной рейтинг
        collector.set_book_genre('Смешарики', 'Мультфильмы')  # можно детям

        children_books = collector.get_books_for_children()

        assert 'Смешарики' in children_books
        assert 'Страшилки' not in children_books
        assert 'Шерлок' not in children_books


    # ---------- favorites: add / delete / get_list_of_favorites_books ----------

    def test_add_book_in_favorites_adds_only_existing_book(self):
        collector = BooksCollector()

        collector.add_new_book('Гарри Поттер')
        collector.add_book_in_favorites('Гарри Поттер')
        collector.add_book_in_favorites('Несуществующая')

        favorites = collector.get_list_of_favorites_books()

        assert 'Гарри Поттер' in favorites
        assert 'Несуществующая' not in favorites

    def test_add_book_in_favorites_cannot_add_same_book_twice(self):
        collector = BooksCollector()

        collector.add_new_book('Гарри Поттер')
        collector.add_book_in_favorites('Гарри Поттер')
        collector.add_book_in_favorites('Гарри Поттер')

        favorites = collector.get_list_of_favorites_books()

        assert favorites.count('Гарри Поттер') == 1

    def test_delete_book_from_favorites_removes_book_if_it_exists(self):
        collector = BooksCollector()

        collector.add_new_book('Гарри Поттер')
        collector.add_book_in_favorites('Гарри Поттер')

        collector.delete_book_from_favorites('Гарри Поттер')

        assert 'Гарри Поттер' not in collector.get_list_of_favorites_books()

    def test_get_list_of_favorites_books_returns_actual_list(self):
        collector = BooksCollector()

        collector.add_new_book('Гарри Поттер')
        collector.add_new_book('Смешарики')

        collector.add_book_in_favorites('Гарри Поттер')
        collector.add_book_in_favorites('Смешарики')

        favorites = collector.get_list_of_favorites_books()

        assert favorites == ['Гарри Поттер', 'Смешарики']