FIRST = 0
LAST = 1


class DMCardContactParser:
    def card_contact(self, associated: dict) -> dict:
        contact = associated.get('contact')
        return {
            'phone': self.masked_phone(phone=contact.get('phone')),
            'email': self.masked_email(email=contact.get('email'))
        }

    def masked_phone(self, phone: str):
        if not phone:
            return
        return f'{phone[:4]}*****{phone[-2:]}'

    def masked_email(self, email: str):
        if not email:
            return
        account_name = email.split('@')[FIRST]
        domain_name = email.split('@')[LAST]
        host_name = domain_name.split('.', 1)[FIRST]
        top_level_domain = domain_name.split('.', 1)[LAST]
        return f"{account_name[:3]}{len(account_name[3:]) * '*'}" \
               f"@{host_name[:2]}{len(host_name[2:]) * '*'}" \
               f".{top_level_domain}"
