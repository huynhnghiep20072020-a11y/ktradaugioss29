from abc import ABC, abstractmethod
class BaseCharacter(ABC):
    """Lớp cơ sở trừu tượng làm khuôn mẫu cho mọi nhân vật trong game."""

    def __init__(self, base_hp):
        self.__base_hp = base_hp

    @property
    def base_hp(self):
        """Property cho phép chỉ đọc lượng máu cơ bản."""
        return self.__base_hp

    @abstractmethod
    def attack_enemy(self):
        """Phương thức trừu tượng quy định logic tính sát thương."""
        pass

    def __add__(self, other):
        """Nạp chồng toán tử cộng để gộp tổng HP của hai nhân vật."""
        if not isinstance(other, BaseCharacter):
            return NotImplemented
        return int(self.base_hp + other.base_hp)


class MagicalStance:
    """Lớp bổ trợ độc lập cung cấp trạng thái cường hóa phép thuật."""

    def attack_enemy(self):
        """Trả về lượng sát thương phép thuật cố định."""
        return 150.0


class Warrior(BaseCharacter):
    """Lớp đại diện cho Chiến binh vật lý."""

    def __init__(self, base_hp, strength):
        super().__init__(base_hp)
        self.strength = strength

    def attack_enemy(self):
        """Tính sát thương dựa trên chỉ số sức mạnh vật lý."""
        return self.strength * 2.5


class Spellblade(Warrior, MagicalStance):
    """Lớp Ma kiếm sĩ, đa kế thừa từ nhánh Chiến binh và Ma pháp."""

    def __init__(self, base_hp, strength):
        super().__init__(base_hp, strength)

    def attack_enemy(self):
        """Ghi đè tính sát thương bằng cách cộng gộp cả 2 nhánh lớp cha."""
        physical_dmg = Warrior.attack_enemy(self)
        magical_dmg = MagicalStance.attack_enemy(self)
        return physical_dmg + magical_dmg


class VolcanoZone:
    """Lớp môi trường độc lập phục vụ kiểm chứng Duck Typing."""

    def activate_buff(self, character):
        """Kích hoạt hiệu ứng môi trường lên nhân vật."""
        print(f"[Duck Typing] Môi trường Vùng Núi Lửa đã được kích hoạt!")
        print(f"Buff: Nhân vật đang ở trạng thái rực cháy, đòn đánh có thêm hiệu ứng thiêu đốt.")



def apply_battleground_effect(environment, character):
    """Hàm toàn cục thực thi hiệu ứng môi trường mà không quan tâm kiểu lớp."""
    try:
        environment.activate_buff(character)
    except AttributeError:
        print("Lỗi: Môi trường truyền vào không hợp lệ hoặc thiếu phương thức activate_buff.")



def main():
    """Hàm điều phối hệ thống quản lý nhân vật CLI."""
    current_hero = None

    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ NHÂN VẬT RPG =====")
        print("1. Khởi tạo Ma kiếm sĩ (Spellblade) và kiểm tra MRO")
        print("2. Giao tranh & Kích hoạt Môi trường (Polymorphism & Duck Typing)")
        print("3. Thoát chương trình")
        print("=========================================")
        
        choice = input("Chọn chức năng (1-3): ").strip()

        match choice:
            case "1":
                print("\n--- KHỞI TẠO MA KIẾM SĨ ---")
                try:
                    hp = int(input("Nhập chỉ số Máu (HP) cơ bản: "))
                    strength = int(input("Nhập chỉ số Sức mạnh (Strength): "))
                    
                    if hp <= 0 or strength < 0:
                        print("Lỗi: Các chỉ số sinh tồn và sức mạnh phải lớn hơn 0.")
                        continue

                    current_hero = Spellblade(base_hp=hp, strength=strength)
                    print("\n>> Khởi tạo nhân vật thành công!")
                   
                    total_hp = current_hero + current_hero
                    print(f">> Tính năng Overloading: Tổng HP nếu nhân vật tự cộng hưởng: {total_hp} HP")
                    
                    print("\n>> Cấu trúc MRO của lớp Spellblade:")
                    for idx, cls in enumerate(Spellblade.__mro__):
                        print(f"  {idx}. {cls.__name__}")
                        
                except ValueError:
                    print("Lỗi: Vui lòng nhập dữ liệu dạng số nguyên.")

            case "2":
                print("\n--- GIAO TRANH & HIỆU ỨNG MÔI TRƯỜNG ---")
                if current_hero is None:
                    print("Hệ thống chưa có nhân vật. Vui lòng khởi tạo ở Chức năng 1 trước.")
                    continue
           
                total_damage = current_hero.attack_enemy()
                print(f">> Nhân vật xuất chiêu! Tổng sát thương gây ra: {total_damage}")
                
                print("\n[Hệ thống] Chuyển đổi chiến trường...")
                volcano_env = VolcanoZone()
                apply_battleground_effect(volcano_env, current_hero)

            case "3":
                print("Đã thoát hệ thống. Hẹn gặp lại!")
                break

            case _:
                print("Lựa chọn không hợp lệ. Vui lòng nhập từ 1 đến 3.")


if __name__ == "__main__":
    main()