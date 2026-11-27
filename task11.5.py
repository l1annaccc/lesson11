class InsufficientFundsException(Exception):
    
    def __init__(self, required_amount: float, current_balance: float, currency: str, transaction_type: str, cost: float) -> None:
        self.required_amount = required_amount
        self.current_balance = current_balance
        self.currency = currency
        self.transaction_type = transaction_type
        self.cost = cost
        super().__init__(f"Недостатньо коштів: Потрібно {required_amount} {currency}, доступно {current_balance} {currency}")

    def handle_insufficient_funds(self, account_balance: float, transaction_amount: float) -> None:
        if transaction_amount < 0:
            raise ValueError("Сума транзакції не може бути від'ємною")
        if self.cost > account_balance:
            if self.transaction_type == "withdrawal":
                print(f"Неможливо здійснити зняття коштів: недостатньо {self.currency}. Потрібно {self.required_amount}, доступно {self.current_balance}.")
            elif self.transaction_type == "transfer":
                print(f"Неможливо здійснити переказ коштів: недостатньо {self.currency}. Потрібно {self.required_amount}, доступно {self.current_balance}.")
        else:
            print(f"Транзакція '{self.transaction_type}' успішно виконана. Залишок {self.currency}: {account_balance - transaction_amount}.")


if __name__ == "__main__":
    account_balance = 100.0
    transaction_amount = 150.0
    currency = "USD"
    transaction_type = "withdrawal"
    cost = transaction_amount

    try:
        if transaction_amount > account_balance:
            raise InsufficientFundsException(transaction_amount, account_balance, currency, transaction_type, cost)
        else:
            account_balance -= transaction_amount
            print(f"Транзакція '{transaction_type}' успішно виконана. Залишок {currency}: {account_balance}.")
    except InsufficientFundsException as e:
        e.handle_insufficient_funds(account_balance, transaction_amount)