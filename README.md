# qa_python
Описание unit-тестов для класса BooksCollector:

1. test_add_new_book_add_books - проверяет, что новая книга добавляется в словарь без указания жанра

2. test_add_new_book_add_book_twice - проверяет, что добавление одной и той же книги больше 1 раза создает только одну запись в словаре

3. test_set_book_genre - проверяет корректность установки жанра для книги из словаря

4. test_get_book_genre - проверяет корректность получения жанра по названию книги

5. test_get_books_with_specific_genre_get_list_of_books - проверяет получение списка книг с определенным жанром

6. test_get_books_genre_get_books - проверяет получение словаря всех книг с жанрами

7. test_get_books_for_children_get_books - проверяет получение книг с жанром, которые подходят детям

8. test_get_books_for_children_list_is_empty - проверяет, что список книг для детей пуст, если жанры книг в словаре имеют возрастного рейтинга

9. test_add_book_in_favorites_add_book - проверяет добавление книги в список избранных

10. test_add_book_in_favorites_book_not_in_books_genre - проверяет, что нельзя добавить в список избранных книгу, которой нет в словаре 

11. test_delete_book_from_favorites_delete_book - проверяет удаление книги из списка избранных

12. test_get_list_of_favorites_books_get_book - проверяет получение списка избранных книг