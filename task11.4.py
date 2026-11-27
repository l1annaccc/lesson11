class  InsufficientResourcesException(Exception):
    
    def __init__(self, required_resource: str, required_amount: int, current_amount: int):
        self.resource_type = required_resource
        self.required_amount = required_amount
        self.current_amount = current_amount
        super().__init__(f"Недостатньо ресурсів: {required_resource}. Потрібно: {required_amount}, доступно: {current_amount}")

    def perform_action(self, action_name: str, player_resources: dict[str, int | float], resource_name: str, cost: int | float):
        if self.resource_type == "gold":
            print(f"Неможливо виконати дію '{action_name}': недостатньо золота. Потрібно {self.required_amount}, доступно {self.current_amount}.")
        elif self.resource_type == "silver":
            print(f"Неможливо виконати дію '{action_name}': недостатньо срібла. Потрібно {self.required_amount}, доступно {self.current_amount}.")
        elif self.resource_type == "bronze":
            print(f"Неможливо виконати дію '{action_name}': недостатньо бронзу. Потрібно {self.required_amount}, доступно {self.current_amount}.")
        else:
            print(f"Неможливо виконати дію '{action_name}': недостатньо ресурсів ({self.resource_type}). Потрібно {self.required_amount}, доступно {self.current_amount}.")
        print(f"Поточні ресурси гравця: {player_resources}")


if __name__ == "__main__":
    player_resources = {"gold": 50, "silver": 20, "bronze": 100}
    action_name = "jewel_crafting"
    resource_name = "silver"
    cost = 25

    try:
        if player_resources[resource_name] < cost:
            raise InsufficientResourcesException(resource_name, cost, player_resources[resource_name])
        else:
            player_resources[resource_name] -= cost
            print(f"Дія '{action_name}' виконана успішно. Залишок {resource_name}: {player_resources[resource_name]}")
    except InsufficientResourcesException as e:
        e.perform_action(action_name, player_resources, resource_name, cost)    