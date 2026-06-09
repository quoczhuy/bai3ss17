import itertools

# Khởi tạo các danh sách toàn cục
teams_list = []
match_schedule = []

def input_teams():
    """
    Chức năng 1: Nhập và chuẩn hóa danh sách đội tuyển.
    Sử dụng split, List Comprehension và loại bỏ đội trùng lặp (Edge Case 3).
    """
    global teams_list
    teams_list.clear() # Xóa dữ liệu cũ nếu nhập lại
    
    raw_input = input("Nhập các đội (cách nhau bởi dấu phẩy): ")
    
    # Chuẩn hóa: tách chuỗi, xóa khoảng trắng thừa và viết hoa
    temp_teams = [team.strip().upper() for team in raw_input.split(',')]
    
    # Bẫy 3: Lọc bỏ tên trùng lặp nhưng vẫn giữ nguyên thứ tự nhập
    for team in temp_teams:
        if team and team not in teams_list:
            teams_list.append(team)
            
    print(f"Đã ghi nhận {len(teams_list)} đội: {teams_list}")

def generate_schedule():
    """
    Chức năng 2: Tạo lịch thi đấu tự động.
    Sử dụng itertools.combinations để sinh tổ hợp cặp đấu không trùng lặp.
    """
    global teams_list, match_schedule
    match_schedule.clear()
    
    # Bẫy 1: Số lượng đội không đủ
    if len(teams_list) < 2:
        print("Lỗi: Cần tối thiểu 2 đội để tạo lịch thi đấu.")
        return
        
    # Tạo tổ hợp chập 2 từ danh sách đội
    matches = itertools.combinations(teams_list, 2)
    
    print("--- LỊCH THI ĐẤU VÒNG BẢNG ---")
    for idx, (team_a, team_b) in enumerate(matches, 1):
        match_str = f"{team_a} vs {team_b}"
        match_schedule.append(match_str)
        print(f"{idx}. {match_str}")
        
    print(f"Tổng số trận đấu: {len(match_schedule)} trận.")

def generate_match_ids():
    """
    Chức năng 3: Tạo mã trận đấu (Match ID).
    Cắt chuỗi, đệm ký tự X và đệm số 0 bằng F-String.
    """
    global match_schedule
    
    # Bẫy 2: Vi phạm trình tự (chưa có lịch thi đấu)
    if not match_schedule:
        print("Vui lòng tạo lịch thi đấu trước khi sinh mã ID.")
        return
        
    print("--- MÃ TRẬN ĐẤU (MATCH ID) ---")
    for idx, match in enumerate(match_schedule, 1):
        # Tách tên 2 đội từ chuỗi trận đấu
        teams = match.split(' vs ')
        team_a = teams[0]
        team_b = teams[1]
        
        # Cắt 3 ký tự đầu và lấp đầy bằng 'X' (căn trái) nếu thiếu
        id_team_a = f"{team_a[:3]:X<3}"
        id_team_b = f"{team_b[:3]:X<3}"
        
        # Ghép mã với số thứ tự có đệm số 0
        match_id = f"M{idx:02d}-{id_team_a}-{id_team_b}"
        
        print(f"Trận {idx} ({match}) \t-> ID: {match_id}")

def start_system():
    """
    Hệ thống menu điều khiển chính (CLI).
    """
    while True:
        print("\n============= ESPORTS MATCHMAKER =============")
        print("1. Nhập danh sách Đội tuyển")
        print("2. Tạo lịch thi đấu (Combinations)")
        print("3. Tạo mã trận đấu tự động (F-String & Cắt chuỗi)")
        print("4. Đóng hệ thống")
        print("==============================================")
        
        choice = input("Chọn chức năng (1-4): ")
        
        if choice == '1':
            print("--- NHẬP DANH SÁCH ---")
            input_teams()
        elif choice == '2':
            generate_schedule()
        elif choice == '3':
            generate_match_ids()
        elif choice == '4':
            print("Hệ thống đóng. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng thử lại.")

# Kích hoạt chương trình
if __name__ == "__main__":
    start_system()                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         