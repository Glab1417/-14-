import ipaddress
import re


def extract_ip(text: str) -> str:
    match = re.search(r'\b(?:\d{1,3}\.){3}\d{1,3}\b', text)
    if match:
        return match.group(0)
    return text.strip()


def task_find_masks():
    print("\n--- Поиск возможных масок (Задания 8-13, 20-22) ---")
    node_str = input("Введите IP-адрес узла (или 0 для выхода): ")
    if node_str.strip() == '0': return
    net_str = input("Введите IP-адрес сети: ")

    try:
        node_ip = extract_ip(node_str)
        net_ip = extract_ip(net_str)

        node_int = int(ipaddress.IPv4Address(node_ip))
        net_int = int(ipaddress.IPv4Address(net_ip))

        valid_masks = []
        for cidr in range(33):
            mask_int = (0xFFFFFFFF << (32 - cidr)) & 0xFFFFFFFF
            if (node_int & mask_int) == net_int:
                mask_obj = ipaddress.IPv4Address(mask_int)
                valid_masks.append((cidr, mask_obj))

        if not valid_masks:
            print("ОШИБКА: Для заданных адресов не существует подходящей маски. Проверьте ввод.")
            return

        print("\nНайдены подходящие маски:")
        print(f"{'Длина':<7} | {'Маска (по байтам)':<15} | {'Всего адресов':<15}")
        print("-" * 45)
        for cidr, mask in valid_masks:
            total_addresses = 2 ** (32 - cidr)
            print(f"/{cidr:<5} | {str(mask):<15} | {total_addresses:<15}")

    except Exception as e:
        print(f"Ошибка обработки: {e}")


def task_count_bits_in_network():
    print("\n--- Анализ битов в IP-адресах сети (Задания 14-16, 23) ---")
    net_str = input("Введите IP-адрес сети (или 0 для выхода): ")
    if net_str.strip() == '0': return
    mask_str = input("Введите маску сети (например, 255.255.255.224): ")

    print("Выберите условие для суммы единиц:")
    print("1 - Четная")
    print("2 - Нечетная")
    print("3 - Не кратна 5 (демоверсия 2025)")
    cond = input("Ваш выбор (1/2/3): ").strip()

    try:
        net_ip = extract_ip(net_str)
        mask_ip = extract_ip(mask_str)

        network = ipaddress.IPv4Network(f"{net_ip}/{mask_ip}", strict=False)

        count = 0
        for ip in range(int(network.network_address), int(network.broadcast_address) + 1):
            ones_count = bin(ip).count('1')

            if cond == '1' and ones_count % 2 == 0:
                count += 1
            elif cond == '2' and ones_count % 2 != 0:
                count += 1
            elif cond == '3' and ones_count % 5 != 0:
                count += 1

        print(f"\nОтвет: {count} IP-адресов подходят под условие.")

    except Exception as e:
        print(f"Ошибка обработки: {e}")


def task_theoretical_nodes():
    print("\n--- Количество адресов по маске (Задания 17-19) ---")
    mask_str = input("Введите маску сети (или 0 для выхода): ")
    if mask_str.strip() == '0': return

    try:
        mask_ip = extract_ip(mask_str)
        mask_int = int(ipaddress.IPv4Address(mask_ip))

        zeros_count = bin(mask_int)[2:].zfill(32).count('0')
        total_ips = 2 ** zeros_count

        print(f"\nДвоичный вид маски: {bin(mask_int)[2:].zfill(32)}")
        print(f"Количество нулей: {zeros_count}")
        print(f"Общее (теоретическое) количество адресов (2^{zeros_count}): {total_ips}")
        print(f"Количество адресов узлов/компьютеров (исключая сеть и broadcast): {total_ips - 2}")

    except Exception as e:
        print(f"Ошибка обработки: {e}")


def main():
    while True:
        print("\n" + "=" * 24)
        print(" "*6 + "МЕНЮ (IPv4)" + 6*" ")
        print("=" * 24)
        print("1. Найти возможные маски, их байты и вместимость (по IP узла и сети)")
        print("2. Анализ единиц в двоичной записи адресов (четность/кратность)")
        print("3. Найти теоретическое количество адресов по маске")
        print("0. Выход")

        choice = input("\nВыберите пункт меню: ").strip()

        if choice == '1':
            task_find_masks()
        elif choice == '2':
            task_count_bits_in_network()
        elif choice == '3':
            task_theoretical_nodes()
        elif choice == '0':
            print("Работа завершена.")
            break
        else:
            print("Неверный ввод. Попробуйте снова.")


if __name__ == "__main__":
    main()
