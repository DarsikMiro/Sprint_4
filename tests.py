import pytest

from main import BooksCollector

# класс TestBooksCollector объединяет набор тестов, которыми мы покрываем наше приложение BooksCollector
# обязательно указывать префикс Test
class TestBooksCollector:

    # пример теста:
    # обязательно указывать префикс test_
    # дальше идет название метода, который тестируем add_new_book_
    # затем, что тестируем add_two_books - добавление двух книг
    # def test_add_new_book_add_two_books(self):
    # создаем экземпляр (объект) класса BooksCollector
    # collector = BooksCollector()

    # добавляем две книги
    # collector.add_new_book('Гордость и предубеждение и зомби')
    # collector.add_new_book('Что делать, если ваш кот хочет вас убить')

    # проверяем, что добавилось именно две
    # словарь books_rating, который нам возвращает метод get_books_rating, имеет длину 2
    # assert len(collector.get_books_rating()) == 2

    # напиши свои тесты ниже
    # чтобы тесты были независимыми в каждом из них создавай отдельный экземпляр класса BooksCollector()
    def test_add_new_book_add_books(self):
        collector = BooksCollector()

        collector.add_new_book("Гордость и предубеждение и зомби")

        assert collector.books_genre["Гордость и предубеждение и зомби"] == ""

    def test_add_new_book_add_book_twice(self):
        collector = BooksCollector()

        collector.add_new_book("Гордость и предубеждение и зомби")
        collector.add_new_book("Гордость и предубеждение и зомби")

        assert len(collector.books_genre) == 1

    def test_set_and_get_book_genre(self):
        collector = BooksCollector()

        collector.add_new_book("Гордость и предубеждение и зомби")
        collector.set_book_genre("Гордость и предубеждение и зомби", "Ужасы")

        assert collector.get_book_genre("Гордость и предубеждение и зомби") == "Ужасы"

    def test_get_books_with_specific_genre_get_list_of_books(self):
        collector = BooksCollector()

        collector.add_new_book("Что делать, если ваш кот хочет вас убить")
        collector.set_book_genre("Что делать, если ваш кот хочет вас убить", "Комедии")

        assert collector.get_books_with_specific_genre("Комедии") == [
            "Что делать, если ваш кот хочет вас убить"
        ]

    def test_get_books_genre_get_books(self):
        collector = BooksCollector()

        collector.add_new_book("Что делать, если ваш кот хочет вас убить")

        assert collector.get_books_genre() == {
            "Что делать, если ваш кот хочет вас убить": ""
        }

    def test_get_books_for_children_get_books(self):
        collector = BooksCollector()

        collector.add_new_book("Все о Муми-троллях")
        collector.set_book_genre("Все о Муми-троллях", "Мультфильмы")

        assert "Все о Муми-троллях" in collector.get_books_for_children()

    @pytest.mark.parametrize(
        "books, genre",
        [("Кладбище домашних животных", "Ужасы"), ("Шерлок Холмс", "Детективы")],
    )
    def test_get_books_for_children_list_is_empty(self, books, genre):
        collector = BooksCollector()

        collector.add_new_book(books)
        collector.set_book_genre(books, genre)

        assert collector.get_books_for_children() == []

    def test_add_book_in_favorites_add_book(self):
        collector = BooksCollector()

        collector.add_new_book("Все о Муми-троллях")
        collector.add_book_in_favorites("Все о Муми-троллях")

        assert "Все о Муми-троллях" in collector.favorites

    def test_add_book_in_favorites_book_not_in_books_genre(self):
        collector = BooksCollector()

        collector.add_book_in_favorites("Книга, которой нет")

        assert "Книга, которой нет" not in collector.favorites

    def test_delete_book_from_favorites_delete_book(self):
        collector = BooksCollector()

        collector.add_new_book("Все о Муми-троллях")
        collector.add_book_in_favorites("Все о Муми-троллях")
        collector.delete_book_from_favorites("Все о Муми-троллях")

        assert "Все о Муми-троллях" not in collector.favorites

    def test_get_list_of_favorites_books_get_book(self):
        collector = BooksCollector()

        collector.add_new_book("Все о Муми-троллях")
        collector.add_book_in_favorites("Все о Муми-троллях")

        assert collector.get_list_of_favorites_books() == ["Все о Муми-троллях"]
