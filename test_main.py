from unittest.mock import patch, mock_open
from main import (
    calculate_total,
    filter_expenses_by_category,
    load_expenses,
    save_expenses,
    delete_expense,
    edit_expenses,
    show_expenses_by_category,
    show_expenses,
    get_expense_date,
    add_expense
)


class TestCalculateTotal:
    def test_calculate_total(self):
        expenses = [
            {"price": 100},
            {"price": 200},
            {"price": 50}
        ]
        result = calculate_total(expenses)
        expected = 350
        assert result == expected


    def test_single_expense(self):
        expenses = [
            {"price": 500}
        ]
        result = calculate_total(expenses)
        expected = 500

        assert result == expected


    def test_empty_expenses(self):
        expenses = []
        result = calculate_total(expenses)
        expected = 0

        assert result == expected


    def test_float_expenses(self):
        expenses = [
            {"price": 10.5},
            {"price": 20.5}
        ]
        result = calculate_total(expenses)
        expected = 31

        assert result == expected


    def test_with_zero_expenses(self):
        expenses = [
            {"price": 0},
            {"price": 100}
        ]
        result = calculate_total(expenses)
        expected = 100

        assert result == expected


class TestFilterExpensesByCategory:
    def test_filter_food_expenses(self):
        expenses = [
            {'category': "food"},
            {'category': "food"},
            {'category': "test"},
            {'category': "education"}
        ]

        result = filter_expenses_by_category("food", expenses)
        expected = [
            {'category': "food"},
            {'category': "food"}
        ]

        assert result == expected


    def test_expenses_empty(self):
        expenses = []

        result = filter_expenses_by_category("", expenses)
        expected = []

        assert result == expected


    def test_invalid_category(self):
        expenses = [
            {'category': "food"},
            {'category': "food"},
            {'category': "test"},
            {'category': "education"}
        ]

        result = filter_expenses_by_category("book", expenses)
        expected = []

        assert result == expected


    def test_all_expenses_same_category(self):
        expenses = [
            {'category': "food"},
            {'category': "food"},
            {'category': "food"},
            {'category': "food"}
        ]

        result = filter_expenses_by_category("food", expenses)
        expected = [
            {'category': "food"},
            {'category': "food"},
            {'category': "food"},
            {'category': "food"}
        ]

        assert result == expected


    def test_one_category(self):
        expenses = [
            {'category': "food"},
            {'category': "test"},
            {'category': "education"}
        ]

        result = filter_expenses_by_category("food", expenses)
        expected = [{'category': "food"}]

        assert result == expected


class TestLoadExpenses:
    def test_file_not_found(self):
        with patch("main.open", side_effect= FileNotFoundError):
            result = load_expenses()
        expected = []
        
        assert result == expected

    
    def test_load_valid_json(self):
        mock_file = mock_open(read_data='[{"price": 1, "category": "test", "description": "test"}]')
        
        with patch("main.open", new=mock_file):
            result = load_expenses()
            
        expected = [{'price': 1, 'category': "test", 'description': "test"}]
        
        assert result == expected
        
        
    def test_invalid_json(self):
        mock_file = mock_open(read_data='{"price": 100')

        with patch("main.open", new=mock_file):
            result = load_expenses()

        expected = []

        assert result == expected
        
        
    def test_json_object_instead_of_list(self):
        mock_file = mock_open(read_data='{"price": 100}')

        with patch("main.open", new=mock_file):
            result = load_expenses()
            
        expected = []

        assert result == expected


class TestSaveExpenses:
    
    def test_save_expenses(self):
        mock_file = mock_open()
        expenses = [{"price": 1, "category": "test", "description": "test"}]
        
        with patch("main.open", new=mock_file):
            save_expenses(expenses)
            
        mock_file.assert_called_once_with("expenses.json", "w", encoding="utf-8")

    
    def test_json_dump_called(self):
        mock_file = mock_open()
        expenses = [{"price": 1, "category": "test", "description": "test"}]
    
        with patch("main.open", new=mock_file):
            with patch("main.json.dump") as mock_dump:
                save_expenses(expenses)
    
        mock_dump.assert_called_once_with(expenses, mock_file(), indent=4, ensure_ascii=False)
        
        
    def test_save_empty_expenses(self):
        mock_file = mock_open()
        expenses = []
    
        with patch("main.open", new=mock_file):
            with patch("main.json.dump") as mock_dump:
                save_expenses(expenses)
    
        mock_dump.assert_called_once_with(expenses, mock_file(), indent=4, ensure_ascii=False)
        
        
class TestDeleteExpense:
    
    def test_delete_empty_expense(self):
        expenses = []
        
        with patch("builtins.print") as mock_print:
            with patch("builtins.input") as mock_input:
                delete_expense(expenses)
        
        mock_print.assert_called_once_with("No expenses found.")
        mock_input.assert_not_called()
        
        
    def test_delete_expense(self):
        expenses = [
            {"price": 100, "category": "food", "description": "lunch"},
            {"price": 200, "category": "taxi", "description": "university"},
            {"price": 300, "category": "books", "description": "python"}
        ]
        
        expected = [
            {"price": 100, "category": "food", "description": "lunch"},
            {"price": 300, "category": "books", "description": "python"}
        ]
        
        with patch("builtins.input", side_effect=['2', 'y']):
            with patch("main.save_expenses") as mock_save:
                with patch("builtins.print") as mock_print:
                    delete_expense(expenses)
            
            
        mock_save.assert_called_once_with(expenses)
        mock_print.assert_any_call("Expense 2 deleted successfully!\n")
        assert expenses == expected
        
        
    def test_delete_invalid_number(self):
        expenses = [
            {"price": 100, "category": "food", "description": "lunch"},
            {"price": 200, "category": "taxi", "description": "university"},
            {"price": 300, "category": "books", "description": "python"}
        ]
 
        expected = [
            {"price": 100, "category": "food", "description": "lunch"},
            {"price": 300, "category": "books", "description": "python"}
        ]
               
        with patch("builtins.input", side_effect=['5', '2', 'y']):
            with patch("main.save_expenses") as mock_save:
                with patch("builtins.print") as mock_print:
                    delete_expense(expenses)
                
        mock_print.assert_any_call("Invalid number.")
        mock_save.assert_called_once_with(expenses)
        mock_print.assert_any_call("Expense 2 deleted successfully!\n")
        assert expenses == expected       
        
        
    def test_delete_invalid_input(self):
        expenses = [
            {"price": 100, "category": "food", "description": "lunch"},
            {"price": 200, "category": "taxi", "description": "university"},
            {"price": 300, "category": "books", "description": "python"}
        ]
        

        expected = [
            {"price": 100, "category": "food", "description": "lunch"},
            {"price": 300, "category": "books", "description": "python"}
        ]
                
        with patch("builtins.input", side_effect=['a', '2', 'y']):
            with patch("main.save_expenses") as mock_save:
                with patch("builtins.print") as mock_print:
                    delete_expense(expenses)
                
        mock_print.assert_any_call("Please enter a valid number.")
        mock_save.assert_called_once_with(expenses)
        mock_print.assert_any_call("Expense 2 deleted successfully!\n")
        assert expenses == expected
        
        
class TestEditExpense:
    
    def test_edit_empty_expenses(self):
        expenses = []
        
        with patch("builtins.print") as mock_print:
            with patch("builtins.input") as mock_input:
                edit_expenses(expenses)
        
        mock_print.assert_called_once_with("No expenses found.")
        mock_input.assert_not_called()
        
        
    def test_edit_expenses(self):
        expenses = [ {"price": 100, "category": "food", "description": "lunch"} ]
        
        expected = [ {"price": 250, "category": "Book", "description": "Python course", "date": "2026-11-16"}]
        
        with patch("builtins.input", side_effect=["1", "book", "python course", "250.0"]):
            with patch("main.get_expense_date", return_value="2026-11-16"):
                with patch("main.save_expenses") as mock_save:
                    with patch("builtins.print") as mock_print:
                        edit_expenses(expenses)
        
        mock_save.assert_called_once_with(expenses)
        mock_print.assert_any_call("Expense edited successfully!\n")
        assert expenses == expected
        
        
    def test_edit_invalid_number_input(self):
        expenses = [ {"price": 100, "category": "food", "description": "lunch"} ]
        
        expected = [ {"price": 250, "category": "Book", "description": "Python course", "date": "2026-11-16"}]
        
        with patch("builtins.input", side_effect=["2" ,"1", "book", "python course", "250.0"]):
            with patch("main.get_expense_date", return_value="2026-11-16"):
                with patch("main.save_expenses") as mock_save:
                    with patch("builtins.print") as mock_print:
                        edit_expenses(expenses)
        
        mock_print.assert_any_call("Invalid number (out of range)! Try again.")
        mock_save.assert_called_once_with(expenses)
        mock_print.assert_any_call("Expense edited successfully!\n")
        assert expenses == expected
        
        
    def test_edit_invalid_string_input(self):
        expenses = [ {"price": 100, "category": "food", "description": "lunch"} ]
        
        expected = [ {"price": 250, "category": "Book", "description": "Python course", "date": "2026-11-16"}]
        
        with patch("builtins.input", side_effect=["a" ,"1", "book", "python course", "250.0"]):
            with patch("main.get_expense_date", return_value="2026-11-16"):
                with patch("main.save_expenses") as mock_save:
                    with patch("builtins.print") as mock_print:
                        edit_expenses(expenses)
        
        mock_print.assert_any_call("Please enter a valid number. Try again.")
        mock_save.assert_called_once_with(expenses)
        mock_print.assert_any_call("Expense edited successfully!\n")
        assert expenses == expected
        
        
    def test_edit_empty_input_category(self):
        expenses = [ {"price": 100, "category": "food", "description": "lunch"} ]
        
        expected = [ {"price": 250, "category": "Book", "description": "Python course", "date": "2026-11-16"}]
        
        with patch("builtins.input", side_effect=["1", "", "book", "python course", "250.0"]):
            with patch("main.get_expense_date", return_value="2026-11-16"):
                with patch("main.save_expenses") as mock_save:
                    with patch("builtins.print") as mock_print:
                        edit_expenses(expenses)
        
        mock_print.assert_any_call("Invalid input!")
        mock_save.assert_called_once_with(expenses)
        mock_print.assert_any_call("Expense edited successfully!\n")
        assert expenses == expected
        
    def test_edit_empty_input_description(self):
        expenses = [ {"price": 100, "category": "food", "description": "lunch"} ]
        
        expected = [ {"price": 250, "category": "Book", "description": "Python course", "date": "2026-11-16"}]
        
        with patch("builtins.input", side_effect=["1", "book", "", "python course", "250.0"]):
            with patch("main.get_expense_date", return_value="2026-11-16"):
                with patch("main.save_expenses") as mock_save:
                    with patch("builtins.print") as mock_print:
                        edit_expenses(expenses)
        
        mock_print.assert_any_call("Invalid input!")
        mock_save.assert_called_once_with(expenses)
        mock_print.assert_any_call("Expense edited successfully!\n")
        assert expenses == expected
        
        
    def test_edit_invalid_price_input(self):
        expenses = [ {"price": 100, "category": "food", "description": "lunch"} ]
    
        expected = [ {"price": 250, "category": "Book", "description": "Python course", "date": "2026-11-16"}]
        
        with patch("builtins.input", side_effect=["1", "book", "python course", "a", "250.0"]):
            with patch("main.get_expense_date", return_value="2026-11-16"):
                with patch("main.save_expenses") as mock_save:
                    with patch("builtins.print") as mock_print:
                        edit_expenses(expenses)
                        
        mock_print.assert_any_call("Please enter a valid number.")
        mock_save.assert_called_once_with(expenses)
        mock_print.assert_any_call("Expense edited successfully!\n")
        assert expenses == expected
    
    
    def test_edit_non_positive_price(self):
        expenses = [ {"price": 100, "category": "food", "description": "lunch"} ]
    
        expected = [ {"price": 250, "category": "Book", "description": "Python course", "date": "2026-11-16"}]
        
        with patch("builtins.input", side_effect=["1", "book", "python course", "-100", "250.0"]):
            with patch("main.get_expense_date", return_value="2026-11-16"):
                with patch("main.save_expenses") as mock_save:
                    with patch("builtins.print") as mock_print:
                        edit_expenses(expenses)
                        
        mock_print.assert_any_call("Price must be positive. Try again.")
        mock_save.assert_called_once_with(expenses)
        mock_print.assert_any_call("Expense edited successfully!\n")
        assert expenses == expected
        
        
    def test_edit_zero_price(self):
        expenses = [ {"price": 100, "category": "food", "description": "lunch"} ]
    
        expected = [ {"price": 250, "category": "Book", "description": "Python course", "date": "2026-11-16"}]
        
        with patch("builtins.input", side_effect=["1", "book", "python course", "0", "250.0"]):
            with patch("main.get_expense_date", return_value="2026-11-16"):
                with patch("main.save_expenses") as mock_save:
                    with patch("builtins.print") as mock_print:
                        edit_expenses(expenses)
                        
        mock_print.assert_any_call("Price must be positive. Try again.")
        mock_save.assert_called_once_with(expenses)
        mock_print.assert_any_call("Expense edited successfully!\n")
        assert expenses == expected
        
        
    def test_edit_infinite_price(self):
        expenses = [ {"price": 100, "category": "food", "description": "lunch"} ]
    
        expected = [ {"price": 250, "category": "Book", "description": "Python course", "date": "2026-11-16"}]
        
        with patch("builtins.input", side_effect=["1", "book", "python course", "inf", "250.0"]):
            with patch("main.get_expense_date", return_value="2026-11-16"):
                with patch("main.save_expenses") as mock_save:
                    with patch("builtins.print") as mock_print:
                        edit_expenses(expenses)
                        
        mock_print.assert_any_call("Price must be positive. Try again.")
        mock_save.assert_called_once_with(expenses)
        mock_print.assert_any_call("Expense edited successfully!\n")
        assert expenses == expected
        
        
    def test_edit_nan_price(self):
        expenses = [ {"price": 100, "category": "food", "description": "lunch"} ]
    
        expected = [ {"price": 250, "category": "Book", "description": "Python course", "date": "2026-11-16"}]
        
        with patch("builtins.input", side_effect=["1", "book", "python course", "nan", "250.0"]):
            with patch("main.get_expense_date", return_value="2026-11-16"):
                with patch("main.save_expenses") as mock_save:
                    with patch("builtins.print") as mock_print:
                        edit_expenses(expenses)
                        
        mock_print.assert_any_call("Price must be positive. Try again.")
        mock_save.assert_called_once_with(expenses)
        mock_print.assert_any_call("Expense edited successfully!\n")
        assert expenses == expected
        
        
    def test_edit_date(self):
        expenses = [ {"price": 100, "category": "food", "description": "lunch", "date": "2026-11-15"} ]
        
        expected = [ {"price": 250, "category": "Book", "description": "Python course", "date": "2026-11-16"}]
        
        with patch("builtins.input", side_effect=["1", "book", "python course", "250.0"]):
            with patch("main.get_expense_date", return_value="2026-11-16") as mock_date:
                with patch("main.save_expenses") as mock_save:
                    with patch("builtins.print") as mock_print:
                        edit_expenses(expenses)
                        
        mock_date.assert_called_once_with("2026-11-15")
        mock_save.assert_called_once_with(expenses)
        mock_print.assert_any_call("Expense edited successfully!\n")
        assert expenses == expected
        
        
    def test_edit_invalid_date(self):
        expenses = [ {"price": 100, "category": "food", "description": "lunch", "date": "2026-11-15"} ]
        
        expected = [ {"price": 250, "category": "Book", "description": "Python course", "date": "2026-11-16"}]
        
        with patch("builtins.input", side_effect=["1", "book", "python course", "250.0", "a", "2026-11-16"]):
            with patch("main.save_expenses") as mock_save:
                with patch("builtins.print") as mock_print:
                    edit_expenses(expenses)
                        
        mock_print.assert_any_call("Invalid date. Please use YYYY-MM-DD.")
        mock_save.assert_called_once_with(expenses)
        mock_print.assert_any_call("Expense edited successfully!\n")
        assert expenses == expected


class TestShowExpensesByCategory:
    
    def test_empty_expenses(self):
        expenses = []
        expected = {}
        
        result = show_expenses_by_category(expenses)
        
        assert result == expected
        
        
    def test_single_expense(self):
        expenses = [{"price": 100, "category": "Food", "description": "Pizza"}]
        expected = {'Food': 100}
        
        result = show_expenses_by_category(expenses)
        
        assert result == expected
        
        
    def test_multiple_expenses_same_category(self):
        expenses = [
            {"price": 100, "category": "Food", "description": "Pizza"},
            {"price": 200, "category": "Food", "description": "Burger"},
            {"price": 50, "category": "Food", "description": "Coffee"}
        ]
        expected = {'Food': 350}
        
        result = show_expenses_by_category(expenses)
                
        assert result == expected
        
        
    def test_multiple_categories(self):
        expenses = [
            {"price": 100, "category": "Food", "description": "Pizza"},
            {"price": 200, "category": "Transport", "description": "Taxi"},
            {"price": 50, "category": "Food", "description": "Coffee"},
            {"price": 300, "category": "Shopping", "description": "Shoes"}
        ]
        expected = {'Food': 150, 'Transport': 200, 'Shopping': 300}
        
        result = show_expenses_by_category(expenses)
                
        assert result == expected
        
        
    def test_float_prices(self):
        expenses = [
            {"price": 10.5, "category": "Food", "description": "Pizza"},
            {"price": 20.5, "category": "Food", "description": "Burger"},
            {"price": 15.75, "category": "Transport", "description": "Taxi"}
        ]
        expected = {'Food': 31.0, 'Transport': 15.75}
        
        result = show_expenses_by_category(expenses)
        
        assert result == expected
        
        
class TestShowExpenses:
    
    def test_show_empty_expenses(self, capsys):
        expenses = []
        expected = "No expenses found.\n"
        show_expenses(expenses)
        
        captured = capsys.readouterr()
        assert captured.out == expected
        
        
    def test_show_single_expense(self, capsys):
        expenses = [
            {
                "price": 100,
                "category": "Food",
                "description": "Pizza",
                "date": "2026-12-01"
            }
        ]
        expected = (
            "Expense 1\n"
            "----------\n"
            "Description: Pizza\n"
            "Category: Food\n"
            "Price: 100\n"
            "Date: 2026-12-01\n\n"
        )
        show_expenses(expenses)
        
        captured = capsys.readouterr()
        assert captured.out == expected
    
    
    def test_show_multiple_expenses(self, capsys):
        expenses = [
            {
                "price": 100,
                "category": "Food",
                "description": "Pizza",
                "date": "2026-12-01"
            },
            {
                "price": 200,
                "category": "Transport",
                "description": "Taxi",
                "date": "2026-12-02"
            }
        ]
        expected = (
            "Expense 1\n"
            "----------\n"
            "Description: Pizza\n"
            "Category: Food\n"
            "Price: 100\n"
            "Date: 2026-12-01\n\n"
            "Expense 2\n"
            "----------\n"
            "Description: Taxi\n"
            "Category: Transport\n"
            "Price: 200\n"
            "Date: 2026-12-02\n\n"
        )

        show_expenses(expenses)
        
        captured = capsys.readouterr()
        assert captured.out == expected
        

class TestGetExpenseDate:
    
    def test_empty_input(self):
        with patch("builtins.input", return_value=""):
            result = get_expense_date("2026-12-03")

        assert result == "2026-12-03"
        
        
    def test_valid_date(self):
        with patch("builtins.input", return_value="2026-12-03"):
            result = get_expense_date()

        assert result == "2026-12-03"
        
        
    def test_invalid_date(self):
        with patch("builtins.input", side_effect=["2026-15-40", "2026-12-03"]):
            with patch("builtins.print") as mock_print:
                result = get_expense_date()
        
        mock_print.assert_called_once_with("Invalid date. Please use YYYY-MM-DD.")
        assert result == "2026-12-03"


    def test_default_current_date(self):
        expected_date = "2026-12-03"

        with patch("main.date") as mock_date:
            mock_date.today.return_value.strftime.return_value = expected_date

            with patch("builtins.input", return_value=""):
                result = get_expense_date()

        assert result == expected_date


class TestAddExpense:
    
    def test_add_expense(self):
        expenses = []
        expected = [
            {
            "price": 150.0,
            "category": "Food",
            "description": "Lunch",
            "date": "2026-12-07"
            }
        ]
        
        with patch("builtins.input", side_effect=["food", "lunch", "150"]):
            with patch("main.get_expense_date", return_value="2026-12-07"):
                with patch("main.save_expenses") as mock_save:
                    add_expense(expenses)

        mock_save.assert_called_once_with(expenses)
        assert expenses == expected
        
        
    def test_empty_category(self, capsys):
        expenses = []
        expected = [
            {
            "price": 150.0,
            "category": "Food",
            "description": "Lunch",
            "date": "2026-12-07"
            }
        ]
        
        with patch("builtins.input", side_effect=["", "   ", "food", "lunch", "150"]):
            with patch("main.get_expense_date", return_value="2026-12-07"):
                with patch("main.save_expenses") as mock_save:
                    add_expense(expenses)
        
        captured = capsys.readouterr()
        assert captured.out.count("Invalid input!") == 2
        mock_save.assert_called_once_with(expenses)
        assert expenses == expected
        
        
    def test_empty_description(self, capsys):
        expenses = []
        expected = [
            {
            "price": 150.0,
            "category": "Food",
            "description": "Lunch",
            "date": "2026-12-07"
            }
        ]
        
        with patch("builtins.input", side_effect=["food", "", "   ", "lunch", "150"]):
            with patch("main.get_expense_date", return_value="2026-12-07"):
                with patch("main.save_expenses") as mock_save:
                    add_expense(expenses)
        
        captured = capsys.readouterr()
        assert captured.out.count("Invalid input!") == 2
        mock_save.assert_called_once_with(expenses)
        assert expenses == expected
        
        
    def test_invalid_price(self, capsys):
        expenses = []
        expected = [
            {
            "price": 150.0,
            "category": "Food",
            "description": "Lunch",
            "date": "2026-12-07"
            }
        ]
        
        with patch("builtins.input", side_effect=["food", "lunch", "abc", "150"]):
            with patch("main.get_expense_date", return_value="2026-12-07"):
                with patch("main.save_expenses") as mock_save:
                    add_expense(expenses)
        
        captured = capsys.readouterr()
        assert captured.out.count("Please enter a valid number.") == 1
        mock_save.assert_called_once_with(expenses)
        assert expenses == expected
        
        
    def test_non_positive_price(self, capsys):
        expenses = []
        expected = [
            {
            "price": 150.0,
            "category": "Food",
            "description": "Lunch",
            "date": "2026-12-07"
            }
        ]
        
        with patch("builtins.input", side_effect=["food", "lunch", "0", "-150", "150"]):
            with patch("main.get_expense_date", return_value="2026-12-07"):
                with patch("main.save_expenses") as mock_save:
                    add_expense(expenses)
        
        captured = capsys.readouterr()
        assert captured.out.count("Price must be positive. Try again.") == 2
        mock_save.assert_called_once_with(expenses)
        assert expenses == expected
        
        
    def test_non_finite_price(self, capsys):
        expenses = []
        expected = [
            {
            "price": 150.0,
            "category": "Food",
            "description": "Lunch",
            "date": "2026-12-07"
            }
        ]
        
        with patch("builtins.input", side_effect=["food", "lunch", "inf", "nan", "150"]):
            with patch("main.get_expense_date", return_value="2026-12-07"):
                with patch("main.save_expenses") as mock_save:
                    add_expense(expenses)
        
        captured = capsys.readouterr()
        assert captured.out.count("Price must be positive. Try again.") == 2
        mock_save.assert_called_once_with(expenses)
        assert expenses == expected