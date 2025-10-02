def test_select_all_users(test_database):
    cursor = test_database.cursor()

    cursor.execute('SELECT * FROM users')
    results = cursor.fetchall()

    assert len(results) == 50

    assert len(results[0]) == 4
    assert isinstance(results[0][1], str)
    assert isinstance(results[0][3], int)

    print(f'{len(results)} users in DataBase')

def test_select_all_users_older_30(test_database):
    cursor = test_database.cursor()

    cursor.execute('SELECT * FROM users WHERE users.age > 30')
    results = cursor.fetchall()

    assert 0 < len(results) < 50

    for user in results:
        assert user[3] > 30

    print(f'Found {len(results)} users older than 30')

def test_count_users_by_age_group(test_database):
    cursor = test_database.cursor()

    cursor.execute('''
        SELECT
            CASE
                WHEN users.age < 20 THEN 'Teen'
                WHEN users.age BETWEEN 20 AND 30 THEN 'Young Adult'
                WHEN users.age BETWEEN 31 AND 50 THEN 'Adult'
                ELSE 'Senior'
            END as age_group,
            COUNT(*) as user_count
        FROM users
        GROUP BY age_group
        ORDER BY user_count DESC
    ''')
    results = cursor.fetchall()

    assert len(results) > 0
    total_users = sum([row[1] for row in results])
    assert total_users == 50

    print(f'Age distribution: {results}')