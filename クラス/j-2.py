#クラス
class Employee:
    def __init__(self, name, dept):
        self.name = name
        self.dept = dept
        self.is_present = False

    def clock_in(self):
        self.is_present = True
        print(f"{self.name}さんが出勤しました。")

    def show_profile(self):
        status = "出勤中"
        if ( self.is_present==False ):
            status = "未出勤"
        print(f"【社員名簿】部署: {self.dept} / 氏名: {self.name}")


def main():
    member1 = Employee("高橋", "総務部")
    member2 = Employee("鈴木", "人事部")

    member1.show_profile()
    member2.show_profile()

    member1.clock_in()
    member1.show_profile()
    return(0)


main()

