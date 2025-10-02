def test_complex_join_with_limit(test_database):
    cursor = test_database.cursor()

    cursor.execute('''
        SELECT u.name, u.email, o.product, o.price
        FROM users u
        JOIN orders o ON u.id = o.user_id
        WHERE o.price > 450
        ORDER BY o.price DESC
        LIMIT 10
    ''')
    results = cursor.fetchall()

    assert len(results) <= 10
    if len(results) > 0:
        assert results[0][3] > 450

    print(f' Top {len(results)} expensive orders: {results}')