from datetime import date


# Часть A

def normalize_addresses(value: str) -> str:
    """Приводит адрес к нижнему регистру и убирает пробелы по краям."""
    return value.strip().lower()


def add_short_body(email: dict) -> dict:
    """Создает короткую версию тела письма (первые 10 символов + ...)."""
    text_body = email.get("body", "")
    email["short_body"] = text_body[:10] + "..."
    return email


def clean_body_text(body: str) -> str:
    """Заменяет табы и переводы строк на пробелы, убирая лишние."""
    replaced_text = body.replace("\t", " ").replace("\n", " ")
    return " ".join(replaced_text.split())


def build_sent_text(email: dict) -> str:
    """Формирует текст письма по заданному шаблону."""
    recipient = email.get("recipient", "")
    sender = email.get("sender", "")
    subject = email.get("subject", "")
    send_date = email.get("date", "")

    display_text = email.get("short_body") or clean_body_text(email.get("body", ""))

    return (
        f"Кому: {recipient}, от {sender}\n"
        f"Тема: {subject}, дата {send_date}\n"
        f"{display_text}"
    )


def check_empty_fields(subject: str, body: str) -> tuple[bool, bool]:
    """Проверяет, пустые ли тема и тело (игнорируя пробелы)."""
    subject_is_empty = not subject.strip()
    body_is_empty = not body.strip()
    return subject_is_empty, body_is_empty


def mask_sender_email(login: str, domain: str) -> str:
    """Возвращает маску email (первые 2 символа + ***@ + домен)."""
    return f"{login[:2]}***@{domain}"


def get_correct_email(email_list: list[str]) -> list[str]:
    """Возвращает список корректных email."""
    correct_list = []
    allowed_domains = (".com", ".ru", ".net")

    for raw_email in email_list:
        email = normalize_addresses(raw_email)

        if "@" not in email or email.startswith("@") or email.endswith("@"):
            continue

        parts = email.split("@")
        if len(parts) != 2:
            continue

        login, domain = parts

        if not login or not domain or domain.startswith("."):
            continue

        if not domain.endswith(allowed_domains):
            continue

        correct_list.append(email)

    return correct_list


def create_email(sender: str, recipient: str, subject: str, body: str) -> dict:
    """Создает базовую структуру словаря письма."""
    return {
        "sender": sender,
        "recipient": recipient,
        "subject": subject,
        "body": body
    }


def add_send_date(email: dict) -> dict:
    """Добавляет текущую дату в формате YYYY-MM-DD."""
    email["date"] = date.today().strftime("%Y-%m-%d")
    return email


def extract_login_domain(address: str) -> tuple[str, str]:
    """Возвращает логин и домен отправителя."""
    login, _, domain = address.partition("@")
    return login, domain


# Часть B

def sender_email(recipient_list: list[str], subject: str, message: str, *, sender="default@study.com") -> list[dict]:
    """Основная функция сборки и отправки писем."""
    if not recipient_list:
        return []

    valid_senders = get_correct_email([sender])
    if not valid_senders:
        return []
    final_sender = valid_senders[0]

    valid_recipients = get_correct_email(recipient_list)
    if not valid_recipients:
        return []

    is_subject_empty, is_body_empty = check_empty_fields(subject, message)
    if is_subject_empty or is_body_empty:
        return []

    recipients_filtered = [r for r in valid_recipients if r != final_sender]
    if not recipients_filtered:
        return []

    clean_subject = normalize_addresses(subject)
    clean_message = clean_body_text(message)

    sender_login, sender_domain = extract_login_domain(final_sender)
    masked_sender_str = mask_sender_email(sender_login, sender_domain)

    emails_result = []
    for recipient in recipients_filtered:
        current_email = create_email(final_sender, recipient, clean_subject, clean_message)
        current_email = add_send_date(current_email)
        current_email["masked_sender"] = masked_sender_str
        current_email = add_short_body(current_email)
        current_email["sent_text"] = build_sent_text(current_email)

        emails_result.append(current_email)

    return emails_result


# БЛОК ДЛЯ ПРОВЕРКИ РАБОТЫ

if __name__ == "__main__":
    # 1. Тестовые данные для функции отправки
    test_recipients = [
        "admin@company.ru",
        "default@study.com",  # Отправитель сам себе (должен отсеяться)
        "test@domain.org",  # Плохой домен (должен отсеяться)
        "user@site.net",
        " hello@corp.ru  "  # С пробелами (должен очиститься и остаться)
    ]

    # 2. Вызываем функцию
    sent_list = sender_email(
        recipient_list=test_recipients,
        subject="  Срочное уведомление  ",
        message="Привет!\nЭто тестовое письмо.\tС табами и переносами."
    )

    # 3. Выводим результат в формате из задания
    print("Результат работы программы:")
    print("[")
    for email in sent_list:
        # Получаем маску для получателя (чтобы вывести masked to)
        r_login, r_domain = extract_login_domain(email["recipient"])
        masked_to = mask_sender_email(r_login, r_domain)

        # Выводим данные
        print(f"    Кому: {masked_to}, от {email['masked_sender']}")
        print(f"    Тема: {email['subject']}, дата {email['date']}")
        print(f"    {email['short_body']}")
        print()  # Пустая строка для красоты
    print("]")