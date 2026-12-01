from attendance import check_attendance

def test_check_attendance():
    result = check_attendance("Suresh", 20, 16)

    expected_output = (
        "Employee Name: Suresh\n"
        "Attendance Percentage: 80.0\n"
        "Status: Eligible"
    )

    assert result == expected_output