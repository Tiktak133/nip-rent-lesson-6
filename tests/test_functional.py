from src.manager import Manager
from src.models import Parameters


def test_total_due_equal_to_sum_of_bills():
    parameters = Parameters()
    manager = Manager(parameters)

    apartment_key = 'apart-polanka'
    year = 2025
    month = 1

    apartment_settlement = manager.get_settlement(apartment_key, year, month)
    tenants_settlements = manager.create_tenants_settlements(apartment_settlement)
    apartment_costs = manager.get_apartment_costs(apartment_key, year, month)

    total_due_from_tenants = sum(
        tenant_settlement.total_due_pln for tenant_settlement in tenants_settlements
    )

    assert apartment_settlement is not None
    assert tenants_settlements is not None
    assert len(tenants_settlements) > 0
    assert apartment_costs is not None
    assert total_due_from_tenants == apartment_costs


def test_get_debtors_no_debtors_when_no_bills():
    parameters = Parameters()
    manager = Manager(parameters)

    # No bills and no transfers for February 2025 → no one owes anything
    debtors = manager.get_debtors(month=2, year=2025)

    assert debtors == []


def test_get_debtors_returns_list_of_tuples():
    parameters = Parameters()
    manager = Manager(parameters)

    debtors = manager.get_debtors(month=1, year=2025)

    assert isinstance(debtors, list)
    for item in debtors:
        assert isinstance(item, tuple)
        assert len(item) == 2


def test_get_debtors_invalid_month_raises():
    parameters = Parameters()
    manager = Manager(parameters)

    try:
        manager.get_debtors(month=0, year=2025)
        assert False, "Expected ValueError"
    except ValueError:
        pass

    try:
        manager.get_debtors(month=13, year=2025)
        assert False, "Expected ValueError"
    except ValueError:
        pass


def test_find_apartments_without_bills_has_bills():
    parameters = Parameters()
    manager = Manager(parameters)

    # January 2025 has bills for apart-polanka
    result = manager.find_apartments_without_bills('apart-polanka', 2025, 1)

    assert result is False


def test_find_apartments_without_bills_no_bills():
    parameters = Parameters()
    manager = Manager(parameters)

    # February 2025 has no bills for apart-polanka
    result = manager.find_apartments_without_bills('apart-polanka', 2025, 2)

    assert result is True


def test_find_apartments_without_bills_unknown_apartment():
    parameters = Parameters()
    manager = Manager(parameters)

    result = manager.find_apartments_without_bills('apart-nonexistent', 2025, 1)

    assert result is None


def test_find_apartments_without_bills_invalid_month_raises():
    parameters = Parameters()
    manager = Manager(parameters)

    try:
        manager.find_apartments_without_bills('apart-polanka', 2025, 0)
        assert False, "Expected ValueError"
    except ValueError:
        pass

    try:
        manager.find_apartments_without_bills('apart-polanka', 2025, 13)
        assert False, "Expected ValueError"
    except ValueError:
        pass

