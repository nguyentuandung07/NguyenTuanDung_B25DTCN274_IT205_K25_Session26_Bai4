from abc import ABC, abstractmethod

# ==========================================
# 1. CẤU TRÚC LỚP (CLASS ARCHITECTURE)
# ==========================================

class Equipment(ABC):
    """Lớp trừu tượng định nghĩa hợp đồng cho mọi trang bị"""
    @abstractmethod
    def calculate_total_damage(self):
        pass

class Weapon(Equipment):
    """Lớp vũ khí vật lý"""
    def __init__(self, name, base_damage, upgrade_level=0):
        self.name = name.title()
        self.base_damage = base_damage
        self.upgrade_level = upgrade_level

    def calculate_total_damage(self):
        return self.base_damage + (self.upgrade_level * 10)

    # Nạp chồng toán tử > (Thẩm định vũ khí)
    def __gt__(self, other):
        # Bẫy 2: Xử lý Lỗi Type khi so sánh
        if not isinstance(other, Equipment):
            raise TypeError("Chỉ có thể dung hợp/so sánh giữa các trang bị!")
        return self.calculate_total_damage() > other.calculate_total_damage()

    # Nạp chồng toán tử + (Dung hợp vũ khí)
    def __add__(self, other):
        # Bẫy 2: Xử lý Lỗi Type khi dung hợp
        if not isinstance(other, Equipment):
            raise TypeError("Chỉ có thể dung hợp/so sánh giữa các trang bị!")
        
        new_name = f"Fusion({self.name} + {other.name})"
        # Yêu cầu: cộng base_damage và cộng gộp upgrade_level
        new_base = self.base_damage + other.base_damage
        new_up = self.upgrade_level + other.upgrade_level
        
        # Luôn trả về Weapon mới
        return Weapon(new_name, new_base, new_up)

class MagicMixin:
    """Lớp hỗ trợ (Mixin) cung cấp thuộc tính phép thuật"""
    def __init__(self, magic_power):
        self.magic_power = magic_power

    def cast_glow(self):
        print(f"✨ Vũ khí đang phát sáng với sức mạnh phép thuật: {self.magic_power}! ✨")

class MagicSword(Weapon, MagicMixin):
    """Lớp Kiếm Ma Thuật - Đa kế thừa"""
    def __init__(self, name, base_damage, upgrade_level, magic_power):
        # Bẫy 3: Khởi tạo Đa kế thừa đúng MRO
        Weapon.__init__(self, name, base_damage, upgrade_level)
        MagicMixin.__init__(self, magic_power)

    def calculate_total_damage(self):
        # Ghi đè: Sát thương vật lý + Sát thương phép thuật
        physical_damage = super().calculate_total_damage()
        return physical_damage + self.magic_power


# ==========================================
# 2. HỆ THỐNG MENU & VẬN HÀNH (MAIN SYSTEM)
# ==========================================

def get_valid_number(prompt_text):
    """Hàm hỗ trợ nhập số nguyên lớn hơn 0"""
    while True:
        try:
            value = int(input(prompt_text))
            if value <= 0:
                print("Giá trị phải lớn hơn 0!")
            else:
                return value
        except ValueError:
            print("Vui lòng nhập một số nguyên hợp lệ!")

def main():
    inventory = []

    while True:
        print("\n===== LÒ RÈN VŨ KHÍ RIKKEI STUDIOS ===================")
        print("1. Xem kho vũ khí & Sát thương tổng")
        print("2. Rèn Vũ khí Vật lý (Tạo Weapon)")
        print("3. Rèn Kiếm Ma Thuật (Tạo MagicSword)")
        print("4. Thẩm định vũ khí (So sánh lớn hơn)")
        print("5. Dung hợp vũ khí (Cộng dồn cấp độ)")
        print("6. Thoát game")
        print("======================================================")
        choice = input("Chọn chức năng (1-6): ")

        # --- CHỨC NĂNG 1: XEM KHO VŨ KHÍ ---
        if choice == '1':
            print("\n--- KHO VŨ KHÍ CỦA NGƯỜI CHƠI ---")
            if not inventory:
                print("Kho vũ khí hiện đang trống.")
                print("Vui lòng rèn vũ khí bằng Chức năng 2 hoặc Chức năng 3.")
            else:
                print(f"{'STT':<5} | {'Tên vũ khí':<29} | {'Loại':<12} | {'Cấp':<5} | {'Sát thương tổng'}")
                print("-" * 80)
                for idx, item in enumerate(inventory, 1):
                    item_type = item.__class__.__name__
                    # Polymorphism in action: Gọi calculate_total_damage() chung cho mọi item
                    total_dmg = item.calculate_total_damage()
                    print(f"{idx:<5} | {item.name:<29} | {item_type:<12} | {item.upgrade_level:<5} | {total_dmg}")

        # --- CHỨC NĂNG 2: RÈN VŨ KHÍ VẬT LÝ ---
        elif choice == '2':
            print("\n--- RÈN VŨ KHÍ VẬT LÝ ---")
            name = input("Nhập tên vũ khí: ")
            base_dmg = get_valid_number("Nhập sát thương gốc: ")
            upgrade_lvl = get_valid_number("Nhập cấp cường hóa: ")
            
            new_weapon = Weapon(name, base_dmg, upgrade_lvl)
            inventory.append(new_weapon)
            
            print("\n>> Rèn vũ khí vật lý thành công!")
            print(f"Tên vũ khí: {new_weapon.name}")
            print("Loại: Weapon")
            print(f"Cấp cường hóa: {new_weapon.upgrade_level}")
            print(f"Sát thương tổng: {new_weapon.calculate_total_damage()}")

        # --- CHỨC NĂNG 3: RÈN KIẾM MA THUẬT ---
        elif choice == '3':
            print("\n--- RÈN KIẾM MA THUẬT ---")
            name = input("Nhập tên kiếm ma thuật: ")
            base_dmg = get_valid_number("Nhập sát thương gốc: ")
            upgrade_lvl = get_valid_number("Nhập cấp cường hóa: ")
            magic_pwr = get_valid_number("Nhập sức mạnh phép thuật: ")
            
            new_magic_sword = MagicSword(name, base_dmg, upgrade_lvl, magic_pwr)
            inventory.append(new_magic_sword)
            
            total_dmg = new_magic_sword.calculate_total_damage()
            physical_dmg = base_dmg + (upgrade_lvl * 10)
            
            print("\n>> Rèn kiếm ma thuật thành công!")
            print(f"Tên vũ khí: {new_magic_sword.name}")
            print("Loại: MagicSword")
            print(f"Cấp cường hóa: {new_magic_sword.upgrade_level}")
            print(f"Sát thương gốc: {new_magic_sword.base_damage}")
            print(f"Sức mạnh phép thuật: {new_magic_sword.magic_power}")
            print(f"Sát thương tổng: {total_dmg}")
            print("Giải thích phép tính:")
            print(f"Sát thương vật lý = {base_dmg} + {upgrade_lvl} * 10 = {physical_dmg}")
            print(f"Sát thương phép  = {magic_pwr}")
            print(f"Sát thương tổng = {physical_dmg} + {magic_pwr} = {total_dmg}")

        # --- CHỨC NĂNG 4: THẨM ĐỊNH VŨ KHÍ ---
        elif choice == '4':
            print("\n--- THẨM ĐỊNH VŨ KHÍ ---")
            if len(inventory) < 2:
                print("Cần ít nhất 2 vũ khí trong kho để thẩm định!")
            else:
                w1, w2 = inventory[0], inventory[1]
                print("Vũ khí thứ nhất:")
                print(f"{w1.name} | Loại: {w1.__class__.__name__} | Sát thương: {w1.calculate_total_damage()}\n")
                print("Vũ khí thứ hai:")
                print(f"{w2.name} | Loại: {w2.__class__.__name__} | Sát thương: {w2.calculate_total_damage()}\n")
                
                # Operator Overloading in action
                try:
                    if w1 > w2:
                        print(f"Kết quả: {w1.name} mạnh hơn {w2.name}.")
                    elif w2 > w1:
                        print(f"Kết quả: {w2.name} mạnh hơn {w1.name}.")
                    else:
                        print("Kết quả: Hai vũ khí có sức mạnh ngang nhau.")
                except TypeError as e:
                    print(f"Lỗi thẩm định: {e}")

        # --- CHỨC NĂNG 5: DUNG HỢP VŨ KHÍ ---
        elif choice == '5':
            print("\n--- DUNG HỢP VŨ KHÍ ---")
            if len(inventory) < 2:
                print("Cần ít nhất 2 vũ khí trong kho để dung hợp!")
            else:
                print("Đang dung hợp 2 vũ khí đầu tiên trong kho...\n")
                w1 = inventory.pop(0) # Lấy và xóa vũ khí 1
                w2 = inventory.pop(0) # Lấy và xóa vũ khí 2 (lúc này đã trượt lên index 0)
                
                print(f"Vũ khí 1: {w1.name} | Cấp: {w1.upgrade_level} | Sát thương tổng: {w1.calculate_total_damage()}")
                print(f"Vũ khí 2: {w2.name} | Cấp: {w2.upgrade_level} | Sát thương gốc (base_damage): {w2.base_damage}\n")
                
                # Operator Overloading in action
                try:
                    new_weapon = w1 + w2
                    inventory.insert(0, new_weapon) # Thêm vũ khí mới vào đầu kho
                    
                    print(">> Dung hợp vũ khí thành công!")
                    print(f"Đã xóa khỏi kho: {w1.name}")
                    print(f"Đã xóa khỏi kho: {w2.name}\n")
                    
                    print(f"Vũ khí mới: {new_weapon.name}")
                    print("Loại: Weapon")
                    print(f"Cấp cường hóa: {new_weapon.upgrade_level}")
                    print(f"Sát thương tổng: {new_weapon.calculate_total_damage()}")
                    
                    print("Giải thích:")
                    print(f"Base damage mới = {w1.base_damage} + {w2.base_damage} = {new_weapon.base_damage}")
                    print(f"Cấp cường hóa mới = {w1.upgrade_level} + {w2.upgrade_level} = {new_weapon.upgrade_level}")
                    print(f"Sát thương tổng = {new_weapon.base_damage} + {new_weapon.upgrade_level} * 10 = {new_weapon.calculate_total_damage()}")
                except TypeError as e:
                    print(f"Lỗi dung hợp: {e}")
                    # Hoàn trả lại vũ khí nếu lỗi
                    inventory.insert(0, w2)
                    inventory.insert(0, w1)

        # --- CHỨC NĂNG 6: THOÁT ---
        elif choice == '6':
            print("\nThoát Lò Rèn. Hẹn gặp lại Anh hùng!")
            break
        else:
            print("\nLựa chọn không hợp lệ. Vui lòng chọn từ 1 đến 6.")

if __name__ == "__main__":
    main()