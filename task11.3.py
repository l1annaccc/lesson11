class GameEventException(Exception):
    """Базовий клас для всіх виключень, пов'язаних з подіями гри"""
    def __init__(self, event_type: str, details: str, message: str = "Виникла помилка події гри") -> None:
        super().__init__(message)
        self.details = details
        self.event_type = event_type


def handle_game_event(event_name: str, event_data: dict):
    _ = event_data
    if event_name == "death":
        raise GameEventException(event_type="death", details="Гравець загинув у грі через падіння з висоти.")
    if event_name == "level_up":
        raise GameEventException(event_type="level_up", details="Гравець досяг нового рівня в грі.")


if __name__ == "__main__":
    try:
        handle_game_event("level_up", {})
    except GameEventException as e:
        print(f"Подія: {e.event_type} \n {e.details}")
        if e.event_type == "death":
            print("Обробка події смерті: Відновлення гравця на останньому контрольному пункті.")
        elif e.event_type == "level_up":
            print("Обробка події підвищення рівня: Відкриття нових можливостей для гравця.")
