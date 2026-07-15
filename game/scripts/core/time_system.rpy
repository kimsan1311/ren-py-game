# ==============================================================================
# HỆ THỐNG THỜI GIAN & BẢN ĐỒ (TIME & MAP SYSTEM)
# ==============================================================================

default day = 1
default time_of_day = 0 # 0: Sáng, 1: Chiều, 2: Tối
default actions_left = 2

# Tên các buổi trong ngày để hiển thị
init python:
    def get_time_string(t):
        if t == 0:
            return "Buổi Sáng"
        elif t == 1:
            return "Buổi Chiều"
        else:
            return "Buổi Tối"

screen map_navigation():
    modal True
    
    # Background Map chung (có thể dùng một background tối hoặc mờ)
    add "bg menu"
    add Solid("#00000080")
    
    # Hiển thị thông tin ngày và giờ ở góc trái
    frame:
        background Solid("#121629e0")
        align (0.02, 0.02)
        padding (20, 15)
        vbox:
            spacing 5
            text "Ngày [day]" size 30 color "#ff7675" bold True
            text get_time_string(time_of_day) size 24 color "#74b9ff"
            text "Hoạt động còn lại: [actions_left]" size 18 color "#dfe4ea"
    
    # Nút bấm các địa điểm
    vbox:
        align (0.5, 0.5)
        spacing 20
        
        textbutton "Bãi biển (Beach)":
            text_size 30
            text_hover_color "#ff7675"
            action Jump("loc_beach")
            
        textbutton "Phòng Gym (Gym)":
            text_size 30
            text_hover_color "#ff7675"
            action Jump("loc_gym")
            
        textbutton "Nhà ăn (Cafeteria)":
            text_size 30
            text_hover_color "#ff7675"
            action Jump("loc_cafeteria")
            
        textbutton "Khu vực sảnh (Resort)":
            text_size 30
            text_hover_color "#ff7675"
            action Jump("loc_resort")
            
        if time_of_day == 1:
            textbutton "Câu lạc bộ bãi biển (Beach Club)":
                text_size 30
                text_hover_color "#ff7675"
                action Jump("loc_beach_club")
                
        textbutton "Phòng ngủ (Kết thúc ngày)":
            text_size 30
            text_color "#ff4757"
            text_hover_color "#ff7675"
            action Jump("force_sleep")


# ==============================================================================
# CÁC LABEL ĐIỀU HƯỚNG
# ==============================================================================

label start_day_loop:
    $ time_of_day = 0
    $ actions_left = 2
    jump map_navigation_loop

label map_navigation_loop:
    # Nếu là buổi tối và đã hết action, ép đi ngủ khi click vào bất cứ đâu (hoặc tự động)
    # Nhưng tạm thời chúng ta để màn hình map hiện ra và người chơi chọn đi ngủ
    call screen map_navigation

# ==============================================================================
# XỬ LÝ SỰ KIỆN Ở CÁC MAP (TẠM THỜI)
# ==============================================================================

label loc_beach:
    if time_of_day == 1:
        scene bg beach night with fade
    else:
        scene bg beach day with fade
        
    p "Gió biển thật mát. Khung cảnh ở đây luôn tuyệt vời."
    call advance_time
    jump map_navigation_loop

label loc_gym:
    scene bg gym with fade
    p "Phòng tập Gym. Có vẻ mọi người đang rất hăng say tập luyện."
    call advance_time
    jump map_navigation_loop
    
label loc_cafeteria:
    if time_of_day == 1:
        scene bg cafeteria night with fade
    else:
        scene bg cafeteria day with fade
        
    p "Nhà ăn của resort. Mùi thức ăn thơm phức."
    call advance_time
    jump map_navigation_loop

label loc_resort:
    if time_of_day == 1:
        scene bg resort night with fade
    else:
        scene bg resort day with fade
        
    p "Khu vực sảnh chính. Rất nhiều khách du lịch qua lại."
    call advance_time
    jump map_navigation_loop

label loc_beach_club:
    scene bg beach club with fade
    p "Câu lạc bộ bãi biển cực kỳ sôi động vào buổi tối!"
    call advance_time
    jump map_navigation_loop

# ==============================================================================
# HÀM TĂNG THỜI GIAN
# ==============================================================================

label advance_time:
    $ actions_left -= 1
    if actions_left <= 0:
        if time_of_day == 0:
            $ time_of_day = 1 # Chuyển sang Chiều (dùng bg night)
            $ actions_left = 1 # Buổi tối chỉ có 1 hoạt động
            p "Trời đã ngả về chiều tối."
        elif time_of_day == 1:
            $ time_of_day = 2 # Hết ngày
            $ actions_left = 0
            p "Trời đã khuya rồi. Mình nên quay về phòng nghỉ ngơi thôi."
            jump force_sleep
    return

label force_sleep:
    scene Solid("#000") with fade
    p "Một ngày làm việc dài đã kết thúc. Mình cần ngủ một giấc thật ngon để chuẩn bị cho ngày mai."
    $ day += 1
    $ time_of_day = 0
    $ actions_left = 2
    "Sáng hôm sau..."
    jump map_navigation_loop

