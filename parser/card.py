temporary_block = "temporary_block"
inactive = "inactive"
blocked = "blocked"
active = "active"


class CardParser:

    def cards(self, card_list: list) -> list:
        cards_parsed = []

        for card in card_list:
            card_parsed = self.__parse(card)

            if card_parsed:
                cards_parsed.append(card_parsed)

        return cards_parsed

    def __parse(self, card: dict) -> dict:
        status = self.__get_status(card)

        if status:
            card = {
                "id": card.get("id"),
                "card": card.get("card"),
                "created_at": card.get("create_at"),
                "better_shop_day": card.get("better_shop_day"),
                "total_limit": card.get("total_limit"),
                "used_limit": card.get("used_limit"),
                "company_id": card.get("company_id"),
                "company_name": card.get("company_name"),
                "status": status,
            }

            return card

    def __get_status(self, card) -> str:
        client_status = card["client_status"]
        client_status_reason = card["client_status_reason"]
        status = card["status"]

        if client_status == "Q":
            if client_status_reason in ["100", "102"]:
                return temporary_block
            elif client_status_reason == "103":
                return inactive

        if status == "B":
            return blocked
        elif status == "L":
            return active
