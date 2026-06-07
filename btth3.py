import itertools
teams_list = []

'''
Chức năng 1: Nhập danh sách Đội tuyển Yêu cầu người dùng nhập tên các đội tuyển trên cùng một dòng, cách nhau bởi dấu phẩy. Hệ thống gọi hàm xử lý:

Dùng split(',') để tách thành List.
Dùng List Comprehension kết hợp .strip().upper() để xóa khoảng trắng thừa và viết hoa tên đội. Gán vào teams_list.

'''
def input_team(teams):
    print("--- NHẬP DANH SÁCH ---")
    teams_inp = input("Nhập các đội (cách nhau bởi dấu phẩy): ")
    list_team = teams_inp.split(",")
    list_team = [team.strip().upper() for team in list_team if team != '']

    teams.extend(list_team)
    
    print(f"Đã ghi nhận {len(list_team)} đội: {list_team}")
    

'''
Chức năng 2: Tạo lịch thi đấu (itertools.combinations) Hệ thống gọi hàm tạo trận đấu:

Sử dụng itertools.combinations(teams_list, 2) để tạo ra tất cả các cặp đấu (Mỗi đội gặp nhau đúng 1 lần, không trùng lặp A đấu B và B đấu A).
Chuyển kết quả về dạng List chứa các chuỗi định dạng "ĐỘI A vs ĐỘI B".
Return danh sách các trận đấu và in ra màn hình.
'''
def create_games(teams):
    list_game = list(itertools.combinations(teams, 2))
    return list_game
    

'''
Chức năng 3: Tạo mã trận đấu tự động Hệ thống gọi hàm xử lý danh sách trận đấu vừa tạo ở chức năng 2.

Đối với mỗi trận đấu (Ví dụ: T1 vs GEN.G), sử dụng .split(' vs ') để tách tên 2 đội.
Lấy 3 ký tự đầu tiên của mỗi đội để ghép thành mã (Sử dụng cắt chuỗi [0:3], nếu tên đội ngắn hơn 3 ký tự thì lấy F-String lấp đầy bằng dấu X thông qua kỹ thuật padding {:X<3}).
Ghép với số thứ tự trận đấu (định dạng 01, 02 thông qua {:02d}).
'''
def create_id_games(teams):
    list_game = create_games(teams)
    for index, game in enumerate(list_game, start=1):
        print(f"{f'Trận {index} ({game[0]} vs {game[1]})':<25} -> ID: M{index:02d}-{game[0][0:3]:X<3}-{game[1][0:3]:X<3}")
        


def main():
    while True:
        choice = input("""
============= ESPORTS MATCHMAKER =============
1. Nhập danh sách Đội tuyển
2. Tạo lịch thi đấu (Combinations)
3. Tạo mã trận đấu tự động (F-String & Cắt chuỗi)
4. Đóng hệ thống
==============================================
Chọn chức năng (1-4): """)
        
        if choice.isdigit():
            choice = int(choice)
        else:
            print("Vui lòng nhập số nguyên 1-4")
            continue
    
        match choice:
            case 1:
                input_team(teams_list)
                
            case 2:
                list_game = create_games(teams_list)
                for index, game in enumerate(list_game, start=1):
                    print(f"{index}. {game[0]} vs {game[1]}")
                print(f"Tổng số trận đấu: {len(list_game)} trận.")
                
            case 3:
                create_id_games(teams_list)
                
            case 4:
                print("Thoát chương trình.")
                break
        
            case _:
                print("Lỗi cú pháp")
                
main()            
                
        